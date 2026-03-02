import os
import json
import threading
import tempfile
from datetime import datetime
from flask import Flask, request, jsonify, Response
from flask_cors import CORS


app = Flask(__name__)
CORS(app, resources={r"/*": {"origins": "*", "methods": ["GET", "POST", "OPTIONS"], "allow_headers": ["*", "Content-Type"], "supports_credentials": False}})

def _dir_writable(path: str) -> bool:
    try:
        os.makedirs(path, exist_ok=True)
        test_file = os.path.join(path, ".perm_test")
        with open(test_file, "w", encoding="utf-8") as f:
            f.write("ok")
        os.remove(test_file)
        return True
    except Exception:
        return False


PREFERRED_DIR = os.environ.get("STORAGE_DATA_DIR") or os.path.join(os.path.dirname(__file__), "data")
FALLBACK_DIR = os.path.join(os.environ.get("LOCALAPPDATA", os.path.expanduser("~")), "remember_data")
DATA_DIR = PREFERRED_DIR if _dir_writable(PREFERRED_DIR) else FALLBACK_DIR
LONG_TERM_FILE = os.path.join(DATA_DIR, "long_term.json")
TEMP_FILE = os.path.join(DATA_DIR, "temp.json")
SESSIONS_FILE = os.path.join(DATA_DIR, "sessions.json")
MEDIA_DIR = os.path.join(DATA_DIR, "media")
CATALOG_FILE = os.path.join(DATA_DIR, "目录.txt")

FILE_LOCK = threading.Lock()
REFERENCE_PROMOTE_THRESHOLD = 5


def ensure_data_dir() -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    os.makedirs(MEDIA_DIR, exist_ok=True)
    for path in [LONG_TERM_FILE, TEMP_FILE, SESSIONS_FILE]:
        if not os.path.exists(path):
            with open(path, "w", encoding="utf-8") as f:
                json.dump([], f, ensure_ascii=False)
    # 确保 目录.txt 存在
    if not os.path.exists(CATALOG_FILE):
        with open(CATALOG_FILE, "w", encoding="utf-8") as f:
            f.write("")


def read_json(path: str):
    with FILE_LOCK:
        if not os.path.exists(path):
            return []
        with open(path, "r", encoding="utf-8") as f:
            try:
                return json.load(f)
            except json.JSONDecodeError:
                return []


def atomic_write_json(path: str, data) -> None:
    with FILE_LOCK:
        fd, tmp_path = tempfile.mkstemp(dir=os.path.dirname(path), prefix=".tmp_", suffix=".json")
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as tmp_f:
                json.dump(data, tmp_f, ensure_ascii=False)
                tmp_f.flush()
                os.fsync(tmp_f.fileno())
            os.replace(tmp_path, path)
        finally:
            if os.path.exists(tmp_path):
                try:
                    os.remove(tmp_path)
                except Exception:
                    pass


def get_all_memories():
    long_term = read_json(LONG_TERM_FILE)
    temp = read_json(TEMP_FILE)
    return long_term, temp


def set_all_memories(long_term, temp):
    atomic_write_json(LONG_TERM_FILE, long_term)
    atomic_write_json(TEMP_FILE, temp)


def _append_catalog_record(memory_id: int, keywords) -> None:
    try:
        kw_list = []
        for k in (keywords or []):
            s = str(k).strip()
            if s:
                kw_list.append(s)
        # 使用制表符分隔 id 和 关键词串
        line = f"{memory_id}\t{','.join(kw_list)}\n"
        with open(CATALOG_FILE, "a", encoding="utf-8") as f:
            f.write(line)
    except Exception:
        pass


def _remove_catalog_record(memory_id: int) -> None:
    try:
        if not os.path.exists(CATALOG_FILE):
            return
        remaining = []
        with open(CATALOG_FILE, "r", encoding="utf-8") as f:
            for line in f:
                try:
                    if str(memory_id) == line.split("\t", 1)[0].strip():
                        continue
                except Exception:
                    pass
                remaining.append(line)
        with open(CATALOG_FILE, "w", encoding="utf-8") as f:
            f.writelines(remaining)
    except Exception:
        pass


@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "ok",
        "data_dir": DATA_DIR,
        "preferred_dir": PREFERRED_DIR,
        "fallback_dir": FALLBACK_DIR
    })


@app.route("/memories", methods=["GET"])
def list_memories():
    long_term, temp = get_all_memories()
    return jsonify({"longTerm": long_term, "temp": temp})


@app.route("/stats", methods=["GET"])
def stats():
    long_term, temp = get_all_memories()
    total_keywords = len({k for m in (long_term + temp) for k in m.get("keywords", [])})
    return jsonify({
        "longTermCount": len(long_term),
        "tempCount": len(temp),
        "totalKeywords": total_keywords
    })


@app.route("/memory", methods=["POST"])
def add_memory():
    if request.method == "OPTIONS":
        return "", 200
    payload = request.get_json(force=True)
    content = payload.get("content", "").strip()
    keywords = payload.get("keywords", [])
    image_urls = payload.get("imageUrls", [])
    is_long_term = bool(payload.get("isLongTerm", False))
    session_id = payload.get("sessionId")
    created_at = payload.get("createdAt") or datetime.utcnow().isoformat()

    if not content:
        return jsonify({"success": False, "error": "content is required"}), 400

    memory = {
        "id": int(datetime.utcnow().timestamp() * 1000),
        "content": content,
        "keywords": keywords,
        "imageUrls": image_urls,
        "isLongTerm": is_long_term,
        "sessionId": session_id,
        "createdAt": created_at,
        "referenceCount": 0,
        "lastReferenced": created_at
    }

    long_term, temp = get_all_memories()
    if is_long_term:
        long_term.append(memory)
    else:
        temp.append(memory)
    set_all_memories(long_term, temp)
    # 写入目录
    _append_catalog_record(memory["id"], memory.get("keywords", []))

    return jsonify({"success": True, "id": memory["id"], "memory": memory})


@app.route("/memory/reference", methods=["POST"])
def reference_memory():
    if request.method == "OPTIONS":
        return "", 200
    payload = request.get_json(force=True)
    memory_id = payload.get("id")
    if memory_id is None:
        return jsonify({"success": False, "error": "id is required"}), 400

    long_term, temp = get_all_memories()

    def find_and_update(arr):
        for m in arr:
            if m.get("id") == memory_id:
                m["referenceCount"] = int(m.get("referenceCount", 0)) + 1
                m["lastReferenced"] = datetime.utcnow().isoformat()
                return m
        return None

    found = find_and_update(long_term)
    moved = False
    if not found:
        found = find_and_update(temp)
        if found and int(found.get("referenceCount", 0)) >= REFERENCE_PROMOTE_THRESHOLD:
            found["isLongTerm"] = True
            found["movedAt"] = datetime.utcnow().isoformat()
            # move from temp to long_term
            temp = [m for m in temp if m.get("id") != memory_id]
            long_term.append(found)
            moved = True

    if not found:
        return jsonify({"success": False, "error": "memory not found"}), 404

    set_all_memories(long_term, temp)
    return jsonify({"success": True, "movedToLongTerm": moved, "memory": found})


@app.route("/search", methods=["POST"])
def search_memories():
    if request.method == "OPTIONS":
        return "", 200
    payload = request.get_json(force=True)
    keywords = payload.get("keywords", [])
    keywords_lower = [str(k).lower() for k in keywords if str(k).strip()]

    long_term, temp = get_all_memories()
    all_memories = long_term + temp
    results = []
    for m in all_memories:
        m_keywords = [str(k).lower() for k in m.get("keywords", [])]
        common = [k for k in m_keywords if any(k in q or q in k for q in keywords_lower)]
        if common:
            result = dict(m)
            result["relevanceScore"] = len(common)
            result["commonKeywords"] = list(set(common))
            results.append(result)

    results.sort(key=lambda x: x["relevanceScore"], reverse=True)
    return jsonify(results)


@app.route("/cleanup", methods=["POST", "OPTIONS"])
def cleanup_temp():
    if request.method == "OPTIONS":
        return "", 200
    payload = request.get_json(force=True)
    # 强制清理：删除所有临时记录或按ids删除
    force_all = bool(payload.get("force_all", False))
    ids = payload.get("ids") or []
    if force_all or (isinstance(ids, list) and len(ids) > 0):
        long_term, temp = get_all_memories()
        before = len(temp)
        if force_all:
            temp = []
        else:
            ids_set = set(ids)
            temp = [m for m in temp if m.get("id") not in ids_set]
        removed = before - len(temp)
        set_all_memories(long_term, temp)
        return jsonify({"success": True, "removed": removed, "force": True})

    ms_interval = int(payload.get("ms_interval", 0))
    if ms_interval <= 0:
        return jsonify({"success": False, "error": "ms_interval must be > 0 or use force_all"}), 400

    threshold_ts = int(datetime.utcnow().timestamp() * 1000) - ms_interval
    long_term, temp = get_all_memories()
    before = len(temp)
    temp = [m for m in temp if _iso_to_ts(m.get("createdAt")) > threshold_ts]
    removed = before - len(temp)
    set_all_memories(long_term, temp)
    return jsonify({"success": True, "removed": removed})


def _iso_to_ts(iso_str: str) -> int:
    try:
        dt = datetime.fromisoformat(str(iso_str).replace("Z", "+00:00"))
        return int(dt.timestamp() * 1000)
    except Exception:
        return 0


@app.route("/clear_all", methods=["POST"])
def clear_all():
    set_all_memories([], [])
    atomic_write_json(SESSIONS_FILE, [])
    return jsonify({"success": True})


@app.route("/export", methods=["GET"])
def export_memories():
    ids_param = request.args.get("ids", "").strip()
    ids = set()
    for part in ids_param.split(","):
        part = part.strip()
        if not part:
            continue
        try:
            ids.add(int(part))
        except ValueError:
            pass

    long_term, temp = get_all_memories()
    all_memories = long_term + temp
    exporting = [m for m in all_memories if not ids or m.get("id") in ids]

    lines = ["AI长期存储系统 - 搜索结果导出", "=" * 50, ""]
    for i, m in enumerate(exporting, 1):
        lines.append(f"{i}. {m.get('content', '')}")

    export_text = "\n".join(lines)
    return Response(export_text, mimetype="text/plain; charset=utf-8")


@app.route("/search_by_ids", methods=["POST"])
def search_by_ids():
    if request.method == "OPTIONS":
        return "", 200
    payload = request.get_json(force=True) or {}
    ids_raw = payload.get("ids")
    ids = set()
    if isinstance(ids_raw, list):
        for v in ids_raw:
            try:
                ids.add(int(v))
            except Exception:
                pass
    elif isinstance(ids_raw, str):
        for part in ids_raw.replace("，", ",").split(","):
            part = part.strip()
            if not part:
                continue
            try:
                ids.add(int(part))
            except Exception:
                pass

    long_term, temp = get_all_memories()
    all_memories = long_term + temp
    if not ids:
        return jsonify([])
    results = [m for m in all_memories if m.get("id") in ids]
    return jsonify(results)


@app.route("/memory/delete", methods=["POST", "OPTIONS"])
def delete_memory():
    if request.method == "OPTIONS":
        return "", 200
    payload = request.get_json(force=True)
    memory_id = payload.get("id")
    if memory_id is None:
        return jsonify({"success": False, "error": "id is required"}), 400

    long_term, temp = get_all_memories()
    before_lt = len(long_term)
    before_tp = len(temp)
    long_term = [m for m in long_term if m.get("id") != memory_id]
    temp = [m for m in temp if m.get("id") != memory_id]
    if len(long_term) == before_lt and len(temp) == before_tp:
        return jsonify({"success": False, "error": "memory not found"}), 404

    set_all_memories(long_term, temp)
    # 同步删除目录中的记录
    try:
        _remove_catalog_record(int(memory_id))
    except Exception:
        pass
    return jsonify({"success": True})


@app.route("/media/upload", methods=["POST", "OPTIONS"])
def media_upload():
    if request.method == "OPTIONS":
        return "", 200
    if "file" not in request.files:
        return jsonify({"success": False, "error": "file is required"}), 400
    file = request.files["file"]
    filename = file.filename or f"media_{int(datetime.utcnow().timestamp()*1000)}"
    safe_name = filename.replace("..", "_")
    target_path = os.path.join(MEDIA_DIR, safe_name)

    # Avoid overwrite by appending numeric suffix
    base, ext = os.path.splitext(target_path)
    counter = 1
    while os.path.exists(target_path):
        target_path = f"{base}_{counter}{ext}"
        counter += 1

    file.save(target_path)
    return jsonify({"success": True, "path": target_path})


# Session endpoints (optional integration)
@app.route("/sessions", methods=["GET"])
def get_sessions():
    sessions = read_json(SESSIONS_FILE)
    return jsonify(sessions)


@app.route("/sessions", methods=["POST"])
def save_session():
    payload = request.get_json(force=True)
    sessions = read_json(SESSIONS_FILE)
    sessions.append(payload)
    atomic_write_json(SESSIONS_FILE, sessions)
    return jsonify({"success": True})


@app.route("/sessions/clear", methods=["POST"])
def clear_sessions():
    atomic_write_json(SESSIONS_FILE, [])
    return jsonify({"success": True})


@app.route("/sessions/delete", methods=["POST", "OPTIONS"])
def delete_session():
    if request.method == "OPTIONS":
        return "", 200
    payload = request.get_json(force=True)
    sid = payload.get("id")
    if sid is None:
        return jsonify({"success": False, "error": "id is required"}), 400
    sessions = read_json(SESSIONS_FILE)
    before = len(sessions)
    sessions = [s for s in sessions if s.get("id") != sid]
    if len(sessions) == before:
        return jsonify({"success": False, "error": "session not found"}), 404
    atomic_write_json(SESSIONS_FILE, sessions)
    return jsonify({"success": True})


def main():
    ensure_data_dir()
    port = int(os.environ.get("STORAGE_PORT", "5002"))
    app.run(host="127.0.0.1", port=port, debug=False, threaded=True)


if __name__ == "__main__":
    main()


