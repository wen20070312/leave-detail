# 请假详情

一个精美的移动端请假详情页面应用，支持编辑请假信息、查看流程记录等功能。

[![Build Android APK](https://github.com/wen20070312/leave-detail/actions/workflows/build-apk.yml/badge.svg)](https://github.com/wen20070312/leave-detail/actions/workflows/build-apk.yml)

## 📱 下载安卓安装包（APK）

| 方式 | 地址 |
| --- | --- |
| 直接下载（最新版，固定地址） | [leave-detail-latest.apk](https://github.com/wen20070312/leave-detail/releases/latest/download/leave-detail-latest.apk) |
| 指定版本 v1.1 | [leave-detail-v1.1.apk](https://github.com/wen20070312/leave-detail/releases/download/v1.1/leave-detail-v1.1.apk) |
| 全部版本 | [Releases 页面](https://github.com/wen20070312/leave-detail/releases) |
| 构建记录 | [Actions 页面](https://github.com/wen20070312/leave-detail/actions/workflows/build-apk.yml) |

- 支持 Android 7.0（API 24）及以上，下载后直接安装即可（网页内加载，无需联网）。
- **v1.1 起支持屏幕自适应**：按 430px 设计稿等比缩放（rem + 动态根字号），窄屏、大显示比例、分屏等机型上文字不再溢出屏幕。
- 使用固定发布签名，v1.1 及以后版本可以直接覆盖安装升级。
- 安装包由 GitHub Actions 自动构建并发布到 Releases，每次推送到 `main` 分支都会自动更新。

## 功能特点

- **请假内容展示**：清晰显示请假开始时间、结束时间、类型、状态等信息
- **流程记录**：查看请假审批流程的完整记录
- **电子签名**：支持手写签名功能
- **快速请假**：根据当前时间自动生成请假时间
- **响应式设计 / 屏幕自适应**：按 430px 设计稿等比缩放，适配任意屏宽与显示大小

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

## 更新记录

- **v1.1**：屏幕自适应——页面尺寸改为 rem 并按视口宽度动态设置根字号（430px 设计稿等比缩放，带溢出兜底收缩）；长文本自动换行/省略；WebView 关闭系统字体缩放与最小字号干扰；改用固定发布签名（release 构建）。
- **v1.0**：首次可用构建，修复 Gradle 插件仓库与 `include ':app'`，发布 Release。

## Android APK 构建说明

`.github/workflows/build-apk.yml` 会在以下时机自动运行：

- 推送到 `main` 分支
- 手动触发（Actions 页面 → Build Android APK → Run workflow）

流程：安装 JDK 17、Android SDK（platform 34 / build-tools 34.0.0）与 Gradle 8.5 → 把 `index.html`、`assets/` 等网页资源复制进 `android/app/src/main/assets/` → 使用仓库 Secrets 中的发布密钥执行 `gradle assembleRelease`（未配置密钥时回退 `assembleDebug`）→ 上传构建产物（Artifact）→ 创建/更新 GitHub Release 并附上 `leave-detail-v<版本>.apk` 与固定名 `leave-detail-latest.apk`。

发布签名相关 Secrets：`RELEASE_KEYSTORE_BASE64`、`RELEASE_STORE_PASSWORD`、`RELEASE_KEY_ALIAS`、`RELEASE_KEY_PASSWORD`。更换密钥会导致已安装用户无法覆盖升级，请妥善备份。

## 许可证

MIT
