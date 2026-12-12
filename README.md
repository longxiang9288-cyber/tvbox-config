# TVBox 十源多仓

十源多仓仅链接公开列出的第三方订阅，不重新托管视频、第三方 JAR 或账号信息。请仅访问你有权使用的内容。本仓库不验证第三方内容的合法性、可用性或播放质量。

1. 在电视上保留原来的配置地址以便切回。
2. 打开 TVBox → 设置 → 配置地址（部分版本叫接口地址），粘贴：
   https://raw.githubusercontent.com/longxiang9288-cyber/tvbox-config/main/config.json
3. 支持多仓的版本会列出 10 条线路，先选饭太硬；要切换时回到多仓列表选其他线路。旧版没有多仓列表时，可以在相同位置直接填写单条源。
4. 这份多仓文件只提供入口，各源由原作者维护。多仓的校验流程仅检查 JSON 结构，不会改写这十条入口。

目录：https://www.juwanhezi.com/jsonlist
饭太硬入口：http://fty.888484.xyz/tv
教程（设置步骤）：https://www.c61y.com/archives/403/#wznav_7

## 自动更新直播（独立入口）

- TVBox 单配置入口：https://raw.githubusercontent.com/longxiang9288-cyber/tvbox-config/main/live.json
- 支持直接填写 M3U 的播放器：https://raw.githubusercontent.com/longxiang9288-cyber/tvbox-config/main/live/my_live.m3u
- 从十源切到直播时，在 TVBox 的设置中换成上方单配置链接；切回点播时恢复原十源链接。部分客户端有独立直播地址，可直接填 M3U，不必切换点播配置。
- GitHub Actions 按教程安排在北京时间每天 06:00（UTC 22:00），也可手动运行。只同步 [fanmingming/live 的 IPv6 列表](https://github.com/fanmingming/live/blob/main/tv/m3u/ipv6.m3u)，不转载视频流；上游列表原样保留，许可证见 `live/LICENSE`。抓取或格式校验失败不会覆盖上次结果，内容没变不会提交。
- 列表可下载不等于频道可播放；需要在电视实际使用的网络验证 IPv6 和频道。
