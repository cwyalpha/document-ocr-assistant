# 统信 UOS V20 x86_64 完整版构建与测试记录

## 构建环境

- 基础镜像：`macrosan/uos:v20-1060`（`linux/amd64`）
- 系统：统信 UOS Server 20 1060e
- 架构：x86_64
- glibc：2.28
- Python：3.12.13（独立运行环境）
- 推理：ONNX Runtime 1.23.2，CPU

Docker Hub 的多架构标签同时提供 amd64 与 arm64；构建时显式指定 `--platform linux/amd64`，防止在异构宿主上选错架构。

## 构建

将 x86_64 离线组件放入 `offline_components/`，然后执行：

```bash
./scripts/build_uos_x86_64_docker.sh --edition full
```

也可通过 `UOS_X86_64_OFFLINE_COMPONENTS` 指定离线组件绝对路径。

## 自动验收范围

- 全量 pytest 回归测试；
- PyInstaller x86_64 绿色目录构建与版本元数据；
- PP-OCRv6 Medium 图片 OCR；
- 0°、90°、180°、270°页面方向检测；
- DOCX 经随包 LibreOffice 7.6.7.2 转换；
- 中文和空格路径下的解压、命令行运行与快捷方式安装；
- Qt offscreen 主窗口创建与非空界面截图。

最终压缩包还会在独立的基础 UOS 容器中重新解压并重复 OCR、Office、快捷方式和 GUI 冒烟测试。

## 2026-09-20 验收结果

- 自动测试：36 项通过，1 项按预期跳过；
- 干净 UOS 基础容器：图片 OCR、DOCX 转换、快捷方式安装、Qt 界面启动全部通过；
- OpenCV 与 Qt 平台插件：本地动态库依赖全部解析；
- 界面：中文字体、主要控件和布局在离屏截图中正常渲染；
- 发布包：`document-ocr-assistant-0.2.0-uos-v20-x86_64-full.tar.gz`；
- 大小：629,682,535 字节；
- SHA-256：`aeb49214e1487b8747354b62bae9caa8dd44e7fd2095546b873616a4dd28df2f`。

## 验收边界

UOS Server 容器不包含真实桌面环境。Qt offscreen 截图可以验证窗口创建和渲染，但不能替代 UOS 桌面真机上的鼠标交互、文件选择器、系统托盘、多显示器截图和全局快捷键验收。
