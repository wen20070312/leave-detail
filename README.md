# 请假详情

一个精美的移动端请假详情页面应用，支持编辑请假信息、查看流程记录等功能。

[![Build Android APK](https://github.com/wen20070312/leave-detail/actions/workflows/build-apk.yml/badge.svg)](https://github.com/wen20070312/leave-detail/actions/workflows/build-apk.yml)

## 📱 下载安卓安装包（APK）

| 方式 | 地址 |
| --- | --- |
| 直接下载（最新版） | [leave-detail-v1.0.apk](https://github.com/wen20070312/leave-detail/releases/latest/download/leave-detail-v1.0.apk) |
| 全部版本 | [Releases 页面](https://github.com/wen20070312/leave-detail/releases) |
| 构建记录 | [Actions 页面](https://github.com/wen20070312/leave-detail/actions/workflows/build-apk.yml) |

- 支持 Android 7.0（API 24）及以上，下载后直接安装即可（网页内加载，无需联网）。
- 安装包由 GitHub Actions 自动构建并发布到 Releases，每次推送到 `main` 分支都会自动更新。

## 功能特点

- **请假内容展示**：清晰显示请假开始时间、结束时间、类型、状态等信息
- **流程记录**：查看请假审批流程的完整记录
- **电子签名**：支持手写签名功能
- **快速请假**：根据当前时间自动生成请假时间
- **响应式设计**：适配手机端显示

## 技术栈

- 纯前端 HTML/CSS/JavaScript
- 响应式布局设计
- Android WebView 壳（离线加载本地页面）
- GitHub Pages 部署 / GitHub Actions 自动打包 APK

## 在线预览

https://wen20070312.github.io/leave-detail/

## 如何使用

1. 访问在线预览地址（或安装安卓 APK）
2. 点击标题区域连续三次可进入编辑模式
3. 在编辑模式中可以修改请假信息、手写签名
4. 点击"生成"按钮快速生成请假时间

## 项目结构

```
.
├── index.html                  # 主页面
├── manifest.json               # PWA 清单
├── service-worker.js           # Service Worker
├── assets/
│   └── sig.png                 # 电子签名图片
├── android/                    # Android 工程（WebView 壳）
│   ├── settings.gradle         # 仓库配置 + include ':app'
│   ├── build.gradle            # AGP 插件声明
│   └── app/
│       ├── build.gradle        # 模块配置
│       └── src/main/
│           ├── AndroidManifest.xml
│           ├── java/com/example/leavedetail/MainActivity.java
│           └── res/            # 主题、颜色、启动图标
├── tools/
│   └── gen_icons.py            # 启动图标生成脚本
└── .github/workflows/
    └── build-apk.yml           # 自动构建 APK 并发布 Release
```

## Android APK 构建说明

`.github/workflows/build-apk.yml` 会在以下时机自动运行：

- 推送到 `main` 分支
- 手动触发（Actions 页面 → Build Android APK → Run workflow）

流程：安装 JDK 17、Android SDK（platform 34 / build-tools 34.0.0）与 Gradle 8.5 → 把 `index.html`、`assets/` 等网页资源复制进 `android/app/src/main/assets/` → `gradle assembleDebug` → 上传构建产物（Artifact）→ 创建/更新 GitHub Release 并附上 `leave-detail-v1.0.apk`。

## 许可证

MIT
