AUTHOR = 'maixun'
SITENAME = 'maixun'
SITEURL = "https://mx597014232.github.io"

PATH = "content"

TIMEZONE = 'Asia/Shanghai'

DEFAULT_LANG = 'Chinese (Simplified)'

# 主题设置
# 可以选择不同的主题，默认使用pelican内置主题
# THEME = 'pelican/themes/simple'  # 使用默认主题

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
# Feed generation is usually not desired when developing
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Blogroll
LINKS = (
    ("Pelican", "https://getpelican.com/"),
    ("Python.org", "https://www.python.org/"),
    ("Jinja2", "https://palletsprojects.com/p/jinja/"),
    ("You can modify those links in your config file", "#"),
)

# Social widget
SOCIAL = (
    ("You can add links in your config file", "#"),
    ("Another social link", "#"),
)

DEFAULT_PAGINATION = 10

# Uncomment following line if you want document-relative URLs when developing
# RELATIVE_URLS = True
