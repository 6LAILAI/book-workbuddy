// 列出当前屏幕上的窗口：number|owner|name|x|y|width|height
// 供 capture_workbuddy_ui.py 定位 WorkBuddy 主窗口，改用 screencapture -l 精确截取。
import CoreGraphics
import Foundation

let opts: CGWindowListOption = [.optionOnScreenOnly, .excludeDesktopElements]
if let list = CGWindowListCopyWindowInfo(opts, kCGNullWindowID) as? [[String: Any]] {
    for w in list {
        let num = w[kCGWindowNumber as String] as? Int ?? 0
        let owner = w[kCGWindowOwnerName as String] as? String ?? ""
        let name = w[kCGWindowName as String] as? String ?? ""
        let b = w[kCGWindowBounds as String] as? [String: Any] ?? [:]
        let x = b["X"] as? Int ?? 0
        let y = b["Y"] as? Int ?? 0
        let bw = b["Width"] as? Int ?? 0
        let bh = b["Height"] as? Int ?? 0
        print("\(num)|\(owner)|\(name)|\(x)|\(y)|\(bw)|\(bh)")
    }
}
