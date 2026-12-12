# TVBox 独立测试配置

先保留电视上原来的饭太硬地址。这个仓库只做新测试入口，不含其 JAR、Cookie 或其他第三方影视接口。

- config.json：独立配置。当前地址假定发布到 longxiang9288-cyber/tvbox-config 的 main 分支，改仓库名时同步改列表地址。
- live/channels.m3u：只链接 Apple Developer 的 HLS 示例，不重新托管视频；它只是连通性测试片，不是电视频道。
- .github/workflows/update.yml：每天北京时间 06:17 或手动触发。默认只验证现有列表。只有确认上游可公开转发后，才设置仓库变量 UPSTREAM_M3U_URL；不得填 Cookie、凭证、带参数的签名链接或无授权来源。更新失败、空列表或格式不对时不覆盖上一版。

## 验收

先确认仓库允许电视匿名读取配置，再用临时入口在 TVBox 测试加载配置、打开测试片；测试成功再换到本人有权公开使用的频道。电视播放必须在实际网络上确认，不能仅以 GitHub 流程绿灯代替。私有仓库不要把访问令牌放进订阅地址。

Apple Developer HLS 示例：https://developer.apple.com/streaming/examples/
GitHub Actions 事件：https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows
