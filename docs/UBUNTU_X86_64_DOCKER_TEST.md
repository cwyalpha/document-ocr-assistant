# Ubuntu 24.04+ x86_64 完整版构建与测试

## 构建基线

- 官方基础镜像：`ubuntu:24.04`（`linux/amd64`）
- 最低系统：Ubuntu 24.04 LTS x86_64
- Python：Ubuntu 24.04 系统 Python 3.12
- 推理：ONNX Runtime，CPU

构建时显式指定 `--platform linux/amd64`，产物不支持 32 位 x86 或 ARM。

## 构建命令

将 x86_64 离线组件放入 `offline_components/`，然后执行：

```bash
./scripts/build_ubuntu_x86_64_docker.sh --edition full
```

也可通过 `UBUNTU_X86_64_OFFLINE_COMPONENTS` 指定离线组件绝对路径。

## 自动验收范围

- pytest 回归测试；
- PyInstaller x86_64 绿色目录构建与版本元数据；
- PP-OCRv6 Medium 图片 OCR；
- 0°、90°、180°、270°页面方向检测；
- DOCX 经随包 LibreOffice 7.6.7.2 转换；
- 中文和空格路径下的解压、命令行运行与快捷方式安装；
- Qt offscreen 主窗口创建与非空界面截图；
- 干净 Ubuntu 24.04 基础容器中的二次验收。

## 2026-09-20 验收结果

- 构建基线：Ubuntu 24.04.5 LTS，glibc 2.39，x86_64；
- 自动测试：36 项通过，1 项按预期跳过；
- 页面方向：0°、90°、180°、270°全部识别并按预期旋正；
- 干净基础容器：图片 OCR、DOCX 转换、快捷方式安装和 Qt 界面启动全部通过；
- LibreOffice：随包 7.6.7.2，直接命令行启动和应用内转换均通过；
- 界面：中文字体、主要控件和布局在 1380×860 离屏截图中正常渲染；
- 发布包：`document-ocr-assistant-0.2.0-ubuntu-24.04-x86_64-full.tar.gz`；
- 大小：616,195,105 字节；
- SHA-256：`a89b41ea6633ce143e563328955274fb0fbfabe8bfaba7dda405c7c1478d9d0c`。

## 2026-10-04 高级设置修复后重新验收

- 已包含跨平台高级设置独立窗口修复，不再挤压主页面中的参数控件。
- 自动测试：37 项通过，1 项按预期跳过。
- 冻结发布包的高级设置：11 个控件在默认及 200% 显示缩放下全部完整显示，关闭、重新打开通过；中文截图检查通过。
- OCR、0°/90°/180°/270°页面方向和 DOCX 转换全部通过。
- 最终 tar.gz 在干净 Ubuntu 24.04 基础容器中通过 SHA-256、动态库、OCR、随包 LibreOffice、快捷方式和主窗口启动检查。
- 新包大小：616,219,705 字节。
- 新包 SHA-256：`9900c219660a384e2c00fdc6fb2af8b8a09abe876a202835d92abe33cb608260`。

## 验收边界

容器不包含真实桌面会话。Qt offscreen 可以验证窗口创建和渲染，但不能替代 Ubuntu 桌面真机上的鼠标交互、文件选择器、系统托盘、多显示器截图和全局快捷键验收。
