import unittest
from kea2 import precondition, prob

class SimpleDebugTest(unittest.TestCase):

    @prob(1.0) # 100%触发
    @precondition(lambda self: self.d(text="笔记").exists)
    def test_main_interface(self):

        print("\n" + "="*50)
        print("[KEA2 DEBUG] 成功触发！检测到主界面（'笔记'标题）。")
        print("="*50)

        # --- 第一步：验证基础触发 ---
        print("[步骤1] 基础触发验证完成。")

        # --- 第二步：尝试一个明确的操作（点击浮动按钮）---
        print("[步骤2] 尝试定位并点击浮动按钮...")
        fab_button = self.d(resourceId="it.feio.android.omninotes.alpha:id/fab_expand_menu_button")
        
        if fab_button.exists:
            print(f"   找到浮动按钮: {fab_button.info}")
            fab_button.click()
            print("   已执行点击操作。")
        else:
            print("   未找到指定ID的浮动按钮。")

        # --- 第三步：打印当前屏幕关键信息 ---
        print("\n[步骤3] 当前屏幕关键信息（辅助分析）:")
        # 打印所有可见文本
        all_texts = [e.info.get('text') for e in self.d(textMatches=".*") if e.info.get('text')]
        print(f"   所有文本元素: {all_texts}")
        # 打印所有可点击元素
        clickable_items = self.d(clickable=True)
        print(f"   可点击元素数量: {clickable_items.count}")

        print("\n[KEA2 DEBUG] 调试脚本执行完毕，交还控制权给Fastbot。")
        print("="*50 + "\n")

if __name__ == '__main__':
    unittest.main()