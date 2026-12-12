# 公众号版

把博客文章转成能直接粘进微信公众号编辑器的版本。

```bash
python3 tools/wechat/build.py bct-overview          # 可以一次写多篇
python3 -m http.server 4101 --bind 127.0.0.1         # 在仓库根目录起一个本地服务
# 浏览器打开 http://127.0.0.1:4101/_wechat/bct-overview.html
```

页面上方三个按钮：复制正文、复制标题、复制摘要。下面是封面（2.35:1 头条、1:1 次条）和手机宽度的预览。

## 它改了什么

- 所有样式写成行内样式（公众号会丢掉 `<style>` 和 class）；grid 改成 flex 换行
- Font Awesome 图标换成 emoji，`::before` / `::after` 换成真的元素
- 小程序码卡片换成黄色虚线框的占位：在那里用编辑器的「小程序」插入卡片，再删掉占位
- 链接只留文字（公众号里外链点不了）。引用别的篇目时，发出以后手动加上公众号文章链接
- webp 截图转成 png，放在 `assets/img/bct/wechat/`；复制时图片地址换成 `https://yinheng.me/...`

## 粘贴前

图片要先能从线上访问：把 `assets/img/bct/wechat/` 推送上线后再复制，公众号编辑器会自动转存外部图片。转存失败的，从 `assets/img/bct/wechat/` 里手动上传替换。

`_wechat/` 是生成物，不入库。
