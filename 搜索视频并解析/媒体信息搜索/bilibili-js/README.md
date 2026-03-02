# Bilibili JavaScript 项目

这是基于 https://github.com/CuteReimu/bilibili.git 的B站API JavaScript项目。

## 安装依赖

```bash
npm install
```

## 使用方法

```javascript
const bilibili = require('./bilibili');

// 搜索视频
bilibili.searchVideo('关键词').then(results => {
    console.log(results);
});
```

## 搜索视频功能

这个项目可以用来搜索B站视频，获取视频信息等功能。
