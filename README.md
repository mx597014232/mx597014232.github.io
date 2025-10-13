# mx597014232.github.io

## 我的个人网站

这是一个使用Python技术栈构建的个人网站，托管在GitHub Pages上。网站设计用于定期执行Python代码并展示运行结果。

[访问我的个人网站](https://mx597014232.github.io)
https://mx597014232.github.io

## 环境配置

安装`uv`（现代化Python包管理器），我们将使用它来配置开发环境。

### 1. 确认uv安装

首先确认uv已正确安装：

```bash
uv --version
```

如果显示版本号，则uv已安装成功。如果未安装，可以访问[uv官方网站](https://github.com/astral-sh/uv)获取安装方法。

### 2. 创建虚拟环境

使用uv创建一个新的Python虚拟环境：

```bash
# 在当前目录创建虚拟环境，并指定Python版本
# 推荐使用Python 3.10，因为它具有更好的稳定性和更广泛的库支持
uv venv --python=3.10

# 激活虚拟环境（Windows PowerShell）
.\.venv\Scripts\activate

# 激活虚拟环境（Linux/Mac）
# source venv/bin/activate
```

### 3. 安装必要的依赖

使用uv安装项目所需的Python包：

```bash
uv pip install pelican markdown ghp-import
```

这些包的作用：
- `pelican`：Python静态网站生成器
- `markdown`：支持Markdown格式内容
- `ghp-import`：用于将网站部署到GitHub Pages

### 4. 后续步骤

环境配置完成后，您可以继续进行以下操作：

1. 初始化Pelican网站
2. 创建和编辑网站内容
3. 配置定期执行Python代码的脚本
4. 设置自动部署到GitHub Pages

### 5. 后续操作

'''bash
使用ghp-import工具将生成的网站内容部署到GitHub Pages。
ghp-import -m Generate Pelican site -b main output --no-jekyll
'''


```bash
# 把网站内容推送到GitHub上，完成最终部署。
git push origin main
```

详细说明将在后续文档中提供。
