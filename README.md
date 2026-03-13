# 街景影像地物自动识别平台 (Street View Imagery Segmentation & Vectorization Platform)

基于深度学习 (DeepLabV3+) 的街景影像自动化语义分割与矢量特征提取软件，使用 PyQt5 构建跨平台桌面图形界面。支持自动裁切大分辨率图像并输出带有地理空间信息的 Shapefile、GeoJSON 以及包含统计数据的可视化分析报表。

## 核心功能介绍

1. **多格式数据支持**: 支持 JPG、PNG 和 TIFF 图像批量导入。自动从 EXIF 获取 GPS 和焦距元数据。
2. **深度学习智能分割**: 内置 DeepLabV3+ 推理引擎。可以通过切换 ResNet-50 / ResNet-101 / MobileNetV2 主干网络兼顾推理性能与精确度。基于分块重叠推理机制，可无缝处理任意大小的高清影像，告别 OOM (显存溢出)。
3. **要素自动化提取与平滑**: 支持 RDP (Ramer-Douglas-Peucker) 拓扑平滑处理，智能过滤并清洗孤岛碎块，一键将栅格掩膜转为带有面积极坐标的特征矢量。
4. **一键生成多元报告**: 支持导出包含空间维度的标准的 GIS 矢量格式（GeoJSON, ESRI Shapefile, AutoCAD DXF），并可生成美观醒目的 Matplotlib 面积占比统计报告。

---

## 环境配置与安装

### 1. 准备运行环境
请确保安装了 Python 3.8+ 版本 (推荐使用 virtualenv 或 conda 管理环境)。

```bash
# 建议新建虚拟环境
python -m venv venv
# 激活环境 (Windows)
.\venv\Scripts\activate

# 从 requirements.txt 安装依赖 (推荐配置 pip 国内镜像源)
pip install -r requirements.txt
```

### 2. 下载预训练权重
由于 GitHub 大文件上传限制，模型权重并未包含在代码仓库中。程序依赖 `.pth` 模型权重文件，请将下载后的预训练权重放至 `checkpoints/` 文件夹内：
*若检查到缺失相关权重，引擎会启动报错。*

* [DeepLabV3+ MobileNet Cityscapes (OS16) 预训练权重下载](https://share.weiyun.com/aSKjdpbL)

*提示：可以根据网络模型切换自定义的 checkpoint。只需放置按照 `best_deeplabv3plus_${backbone}_${dataset}_os16.pth` 格式命名的文件进入 checkpoints 文件夹即可。*

---

## 快速使用

1. 确保权重和环境已配置无误。在项目根目录下，启动软件主界面：
   ```bash
   python main.py
   ```
2. **导入文件**: 点击界面左侧的【添加图片...】批量导入街景影像材料。
3. **配置模型**: 在右侧功能面板选择您要识别的地物类别（可多选）和计算设备（支持 GPU 自动检测），以及重叠分割块大小。
4. **运行处理**: 点击下方的【处理全部影像...】，等待进度条和左下角状态提示完成。
5. **检阅与导出**: 在中间的工作区画板可预览不同层级的特征和掩膜；最后在最右侧的【导出面板】保存数据及图表即可。

---

## 许可证及致谢
本项目前端及数据对接处理架构由个人开发者开源。深度强化网络实现部分核心引用致谢：
* **[VainF/DeepLabV3Plus-Pytorch](https://github.com/VainF/DeepLabV3Plus-Pytorch)** (本项目内部包含了提取出的 ResNet及MobileNet 权重重映射机制以保证网络检查点能原样加载匹配)。
