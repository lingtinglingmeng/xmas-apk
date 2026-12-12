# 圣诞快乐 → APK 打包说明

把原来的终端脚本改成了 Kivy 图形界面版，可直接打包成安卓 APK。

## 文件
- `main.py`          图形界面主程序（改这里自定义名字/日期）
- `buildozer.spec`   打包配置
- `.github/workflows/build-apk.yml`  云端自动打包

## 自定义
打开 `main.py` 顶部：
```python
NAME = "某某"      # 改成名字
BIRTHDAY_MONTH = 12
BIRTHDAY_DAY = 25
```

## 方式一：本地打包（Linux / WSL）
```bash
sudo apt update
sudo apt install -y python3-pip git openjdk-17-jdk \
    autoconf libtool pkg-config zlib1g-dev
pip install buildozer cython==0.29.33
buildozer -v android debug      # 首次会下载 SDK/NDK，较慢
# 产物在 bin/*.apk
```

## 方式二：GitHub 云端打包（免装环境，推荐）
1. 新建 GitHub 仓库，把这几个文件连同 `.github/` 一起推上去
2. push 后 Actions 自动构建，跑完在 Artifacts 下载 `merrychristmas-apk`
3. 或到仓库 Actions 页面手动点 “Run workflow”

## 安装
把 APK 传到安卓手机，允许“未知来源”安装即可。

> 备注：原脚本是命令行程序，安卓无终端窗口看不到输出，
> 所以已改为界面版（圣诞树、倒计时、点按钮放烟花/换祝福）。
