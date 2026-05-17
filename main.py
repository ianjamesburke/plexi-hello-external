#!/usr/bin/env python3
from plexi_sdk import App, RenderContext, BG, ACCENT, MUTED, FG, PAD, HEADING, BODY, CAPTION


class HelloExternal(App):
    async def on_init(self, ctx: RenderContext) -> None:
        ctx.status_summary("External app running")
        self.emit.info("hello-external: loaded from external repo")

    def on_render(self, ctx: RenderContext) -> None:
        ctx.clear(BG)
        ctx.text(PAD, PAD, "Hello from an external repo",
                 size=HEADING, color=ACCENT, bold=True, monospace=True)
        ctx.text(PAD, PAD + HEADING + 12,
                 "This app was installed via: plexi install github:ianjamesburke/plexi-hello-external",
                 size=CAPTION, color=MUTED, monospace=True)
        ctx.text(PAD, PAD + HEADING + 12 + CAPTION + 20,
                 f"Pane size: {ctx.w:.0f} x {ctx.h:.0f}",
                 size=BODY, color=FG, monospace=True)


HelloExternal().run()
