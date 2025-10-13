# 个人网站设置指南

本指南将帮助您完成个人网站的初始化、配置和部署过程。

## 第1步：初始化Pelican网站

在已配置好的Python环境中，执行以下命令初始化Pelican网站：

```bash
# 确保已激活虚拟环境
.\.venv\Scripts\activate

# 初始化Pelican网站
pelican-quickstart
```

执行上述命令后，会出现一系列配置问题，请根据提示进行设置：

```
> Where do you want to create your new web site? [.]  # 按回车使用当前目录
> What will be the title of this web site?  # 输入您的网站标题
> Who will be the author of this web site?  # 输入您的名字
> What will be the default language of this web site? [en]  # 可以设置为 zh-CN
> Do you want to specify a URL prefix? e.g., https://example.com   (Y/n) n  # 暂时不需要
> Do you want to enable article pagination? (Y/n) Y  # 启用文章分页
> How many articles per page do you want? [10]  # 每页显示10篇文章
> What is your time zone? [Europe/Paris] Asia/Shanghai  # 设置时区为上海
> Do you want to generate a tasks.py/Makefile to automate generation and publishing? (Y/n) Y  # 生成自动化脚本
> Do you want to upload your website using FTP? (y/N) N  # 不使用FTP
> Do you want to upload your website using SSH? (y/N) N  # 不使用SSH
> Do you want to upload your website using Dropbox? (y/N) N  # 不使用Dropbox
> Do you want to upload your website using S3? (y/N) N  # 不使用S3
> Do you want to upload your website using Rackspace Cloud Files? (y/N) N  # 不使用Rackspace
> Do you want to upload your website using GitHub Pages? (y/N) Y  # 使用GitHub Pages
> Is this your personal page (username.github.io)? (y/N) Y  # 是个人页面
```

完成上述配置后，Pelican会在当前目录生成必要的文件和目录结构。

## 第2步：配置网站设置

编辑生成的`pelicanconf.py`文件，根据需要进行自定义配置：

```python
# 基本设置
aUTHOR = '您的名字'
SITENAME = '网站标题'
SITEURL = 'https://mx597014232.github.io'  # 部署后使用的URL

# 目录设置
PATH = 'content'
OUTPUT_PATH = 'output/'

# 时间设置
TIMEZONE = 'Asia/Shanghai'
DEFAULT_LANG = 'Chinese (Simplified)'

# 主题设置
# 可以选择不同的主题，默认使用pelican内置主题
THEME = 'pelican/themes/simple'

# 插件设置
PLUGIN_PATHS = ['./plugins']
PLUGINS = ['summary', 'related_posts']  # 根据需要启用插件

# 导航设置
MENUITEMS = [
    ('首页', '/'),
    ('关于', '/pages/about.html'),
    ('代码结果', '/category/results.html'),
]

# 其他设置
FEED_ALL_ATOM = 'feeds/all.atom.xml'
CATEGORY_FEED_ATOM = 'feeds/{slug}.atom.xml'
USE_FOLDER_AS_CATEGORY = True
DEFAULT_PAGINATION = 10
```

## 第3步：创建网站内容

1. 在项目根目录创建`content`文件夹（如果不存在）：

```bash
mkdir content
```

2. 创建一个简单的关于页面：

```bash
cd content
mkdir pages
cd pages
notepad about.md
```

在`about.md`文件中输入以下内容：

```markdown
Title: 关于我
Date: 2023-01-01 00:00
Modified: 2023-01-01 00:00
Category: Pages
Slug: about
Authors: 您的名字
Summary: 关于我的简介

## 关于我

这是我的个人网站，用于分享我的Python学习和项目经验。

## 网站内容

- Python代码执行结果展示
- 学习笔记
- 项目分享
```

## 第4步：本地预览网站

在项目根目录执行以下命令生成并预览网站：

```bash
# 生成网站
pelican content -o output -s pelicanconf.py

# 启动本地服务器预览
pelican -l content -o output -s pelicanconf.py
```

然后在浏览器中访问 `http://localhost:8000` 查看网站效果。

## 第5步：创建自动更新脚本

接下来，创建两个Python脚本，用于自动执行您的代码并更新网站内容。

### update_site.py

创建一个用于执行您的Python代码并更新网站内容的脚本：

```python
# update_site.py
import os
import subprocess
from datetime import datetime

def main():
    # 1. 执行您的Python代码（将下面的路径替换为您实际的Python脚本路径）
    script_path = "path/to/your_script.py"  # 替换为您的Python脚本路径
    
    print(f"执行Python代码: {script_path}")
    try:
        result = subprocess.run(
            ["python", script_path],
            capture_output=True,
            text=True,
            timeout=300  # 设置超时时间（秒）
        )
        
        # 2. 将结果保存为Markdown文件
        output_file = os.path.join("content", "results.md")
        with open(output_file, "w", encoding="utf-8") as f:
            f.write("# 代码执行结果\n\n")
            f.write(f"**执行时间**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
            f.write("## 输出结果\n\n")
            f.write(f"```\n{result.stdout}\n```\n\n")
            
            if result.stderr:
                f.write("## 错误信息\n\n")
                f.write(f"```\n{result.stderr}\n```\n")
        
        # 3. 生成网站
        print("生成网站...")
        subprocess.run(["pelican", "content"])
        
        print("网站内容更新完成！")
        
    except Exception as e:
        print(f"执行过程中发生错误: {str(e)}")

if __name__ == "__main__":
    main()
```

### deploy.py

创建一个用于将网站部署到GitHub Pages的脚本：

```python
# deploy.py
import os
import subprocess

def deploy_to_github_pages():
    # 检查是否已生成网站
    if not os.path.exists("output"):
        print("错误: 网站尚未生成，请先运行update_site.py")
        return
    
    try:
        # 使用ghp-import工具部署
        print("部署网站到GitHub Pages...")
        result = subprocess.run(
            ["ghp-import", "-n", "-p", "-f", "output"],
            capture_output=True,
            text=True
        )
        
        if result.returncode == 0:
            print("部署成功！")
            print("您的网站将在几分钟内更新：https://mx597014232.github.io")
        else:
            print(f"部署失败: {result.stderr}")
    
    except Exception as e:
        print(f"部署过程中发生错误: {str(e)}")

if __name__ == "__main__":
    deploy_to_github_pages()
```

## 第6步：设置定期执行任务

在Windows系统上，您可以使用任务计划程序来定期运行更新脚本：

1. 按 `Win + R`，输入 `taskschd.msc` 并按回车打开任务计划程序
2. 点击右侧的"创建任务"，输入任务名称
3. 在"触发器"选项卡中，点击"新建"，设置定期执行的时间和频率
4. 在"操作"选项卡中，点击"新建"，设置操作类型为"启动程序"
5. 在"程序/脚本"中输入Python解释器的路径（例如：`C:\projects\mx597014232.github.io\venv\Scripts\python.exe`）
6. 在"添加参数"中输入脚本路径（例如：`update_site.py`）
7. 在"起始于"中输入项目根目录路径（例如：`C:\projects\mx597014232.github.io`）
8. 点击"确定"保存设置

如果您希望在网站内容更新后自动部署，可以修改`update_site.py`脚本，在最后添加调用`deploy.py`的代码。

## 第7步：完整工作流程

完成上述设置后，您的个人网站将实现以下工作流程：

1. 定期任务触发`update_site.py`执行您的Python代码
2. 脚本获取执行结果并更新网站内容
3. 自动调用`deploy.py`将更新后的网站部署到GitHub Pages
4. 用户可以通过`https://mx597014232.github.io`访问最新结果

## 扩展建议

1. **自定义主题**：您可以探索更多Pelican主题，或创建自己的主题
2. **添加更多内容**：除了代码执行结果，还可以添加博客文章、项目展示等内容
3. **配置自定义域名**：为您的网站配置一个专属域名
4. **添加Google Analytics**：跟踪网站访问情况

希望这个指南对您有所帮助！如有任何问题，请随时查阅Pelican官方文档或寻求社区支持。