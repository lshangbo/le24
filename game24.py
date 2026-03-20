#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
24点游戏 - 适合小孩的数学益智游戏
游戏规则：给定4个数字，使用加减乘除和括号，使结果等于24
"""

import random
import itertools
import re
from typing import List, Optional, Tuple

class Game24:
    """24点游戏类"""
    
    def __init__(self):
        self.numbers: List[int] = []
        self.solution: Optional[str] = None
    
    def generate_numbers(self, difficulty: str = 'easy') -> List[int]:
        """生成4个数字，难度分为 easy, medium, hard"""
        while True:
            if difficulty == 'easy':
                # 简单：数字1-10，保证有解
                self.numbers = [random.randint(1, 10) for _ in range(4)]
            elif difficulty == 'medium':
                # 中等：数字1-13
                self.numbers = [random.randint(1, 13) for _ in range(4)]
            else:
                # 困难：数字1-20
                self.numbers = [random.randint(1, 20) for _ in range(4)]
            
            if self.solve():
                return self.numbers
    
    def solve(self) -> Optional[str]:
        """寻找24点的解法"""
        operators = ['+', '-', '*', '/']
        
        for nums in itertools.permutations(self.numbers):
            for ops in itertools.product(operators, repeat=3):
                # 尝试不同的括号组合
                expressions = [
                    f"({nums[0]}{ops[0]}{nums[1]}){ops[1]}{nums[2]}{ops[2]}{nums[3]}",
                    f"{nums[0]}{ops[0]}({nums[1]}{ops[1]}{nums[2]}){ops[2]}{nums[3]}",
                    f"{nums[0]}{ops[0]}{nums[1]}{ops[1]}({nums[2]}{ops[2]}{nums[3]})",
                    f"({nums[0]}{ops[0]}{nums[1]}){ops[1]}({nums[2]}{ops[2]}{nums[3]})",
                    f"(({nums[0]}{ops[0]}{nums[1]}){ops[1]}{nums[2]}){ops[2]}{nums[3]}",
                    f"{nums[0]}{ops[0]}(({nums[1]}{ops[1]}{nums[2]}){ops[2]}{nums[3]})",
                ]
                
                for expr in expressions:
                    try:
                        # 检查除数是否为0
                        if '/0' in expr:
                            continue
                        result = eval(expr)
                        if abs(result - 24) < 0.0001:
                            self.solution = expr
                            return expr
                    except:
                        continue
        
        self.solution = None
        return None
    
    def validate_expression(self, user_input: str) -> Tuple[bool, str]:
        """验证用户输入的表达式"""
        # 清理输入
        user_input = user_input.replace(' ', '')
        
        # 检查是否只包含允许的字符合数字
        allowed_pattern = r'^[\d\+\-\*\/\(\)]+$'
        if not re.match(allowed_pattern, user_input):
            return False, "❌ 输入包含非法字符！只能使用数字、+、-、*、/、(、)"
        
        # 检查是否使用了正确的数字
        user_nums = re.findall(r'\d+', user_input)
        user_nums = [int(n) for n in user_nums]
        
        if sorted(user_nums) != sorted(self.numbers):
            return False, f"❌ 必须使用且仅使用这4个数字：{self.numbers}"
        
        # 计算结果
        try:
            if '/0' in user_input:
                return False, "❌ 除数不能为0！"
            result = eval(user_input)
            if abs(result - 24) < 0.0001:
                return True, f"🎉 太棒了！{user_input} = {result}"
            else:
                return False, f"❌ 结果是 {result}，不是24，再试试！"
        except Exception as e:
            return False, f"❌ 表达式有误：{str(e)}"


def print_welcome():
    """打印欢迎界面"""
    print("\n" + "=" * 50)
    print("       🎮 欢迎来到24点游戏！ 🎮")
    print("=" * 50)
    print("\n📖 游戏规则：")
    print("   1. 你会看到4个数字")
    print("   2. 使用 + - * / 和括号 ()")
    print("   3. 让计算结果等于24")
    print("   4. 每个数字必须使用且只能使用一次")
    print("\n💡 示例：")
    print("   数字：3, 8, 3, 8")
    print("   答案：8 / (3 - 8 / 3) = 24")
    print("=" * 50)


def get_difficulty() -> str:
    """获取难度选择"""
    print("\n请选择难度：")
    print("  1. 🌟 简单 (数字1-10)")
    print("  2. 🌟🌟 中等 (数字1-13)")
    print("  3. 🌟🌟🌟 困难 (数字1-20)")
    
    while True:
        choice = input("\n请输入选项 (1/2/3): ").strip()
        if choice == '1':
            return 'easy'
        elif choice == '2':
            return 'medium'
        elif choice == '3':
            return 'hard'
        else:
            print("无效选项，请重新选择！")


def play_game():
    """主游戏循环"""
    print_welcome()
    difficulty = get_difficulty()
    
    game = Game24()
    score = 0
    round_num = 0
    
    while True:
        round_num += 1
        print(f"\n{'='*50}")
        print(f"第 {round_num} 关 | 得分：{score}")
        print(f"{'='*50}")
        
        # 生成新数字
        game.generate_numbers(difficulty)
        print(f"\n🎯 请让以下4个数字计算出24：")
        print(f"   【 {'  '.join(map(str, game.numbers))} 】")
        
        attempts = 0
        max_attempts = 5
        
        while attempts < max_attempts:
            print(f"\n剩余机会：{max_attempts - attempts}")
            user_input = input("请输入你的算式 (或输入 'h' 求助, 'q' 退出, 'n' 下一题): ").strip()
            
            if user_input.lower() == 'q':
                print(f"\n👋 游戏结束！最终得分：{score}")
                return
            elif user_input.lower() == 'n':
                print("跳过此题...")
                break
            elif user_input.lower() == 'h':
                if game.solution:
                    print(f"💡 提示：一种可能的解法是 {game.solution}")
                else:
                    print("😅 这题好像无解，换一题吧！")
                attempts += 1
                continue
            
            # 验证答案
            is_correct, message = game.validate_expression(user_input)
            print(message)
            
            if is_correct:
                score += 10
                print("✨ 答对了！+10分")
                break
            else:
                attempts += 1
        
        if attempts >= max_attempts:
            if game.solution:
                print(f"\n💡 参考答案：{game.solution}")
            else:
                print("\n这题可能无解哦～")


if __name__ == "__main__":
    try:
        play_game()
    except KeyboardInterrupt:
        print("\n\n👋 下次再见！")
    except Exception as e:
        print(f"\n发生错误：{e}")
