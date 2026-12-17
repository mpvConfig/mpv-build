<div align="center">
<h1 align="center">自动构建更换mpv播放器图标</h1>
<p align="center">Automatically build and change the mpv player icon</p>
  <img alt="mpv" width="120" src="https://mpvconfig.github.io/images/logo-main.svg">
</div>

> [!TIP]
>
> 每日(UTC 00:00 运行一次)自动检测自动构建出产物  
> 每月自动清理旧发行版本，仅保留最近30条。   
> 取自上游 https://github.com/zhongfly/mpv-winbuild   


### 简介

- 目的：为了适配 https://mpvconfig.github.io/docs 图标，一套开箱即用的 MPV 播放器配置：现代化主题、智能右键菜单、画质超分/插帧/补帧与常用插件。轻量、灵活，支持 Windows / macOS / Linux
- 源码：https://github.com/akFace/mpv.config

下载最新版

<a href="https://github.com/mpvConfig/build-mpv/releases/latest"><img alt="Releases" src="https://img.shields.io/github/v/release/mpvConfig/build-mpv.svg?style=for-the-badge&labelColor=140B2D&label=%E2%86%93%20Download&color=00B8D4"></a>

### 手动生成 ico

```
python create_icon.py
```
