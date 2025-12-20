#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
实验1：版本管理协作 - 登录功能模块
功能描述：实现用户账号密码验证、输入合法性检查、登录状态返回
作者：你的名字
日期：2025-XX-XX
"""

# 模拟数据库存储的合法用户（实际项目中会连接数据库）
VALID_USERS = {
    "admin": "Admin@123",  # 管理员账号
    "user01": "User123456",  # 普通用户1
    "test02": "Test@6789"    # 测试用户2
}

def check_input_format(username: str, password: str) -> tuple[bool, str]:
    """
    检查用户名和密码的输入格式合法性
    :param username: 输入的用户名
    :param password: 输入的密码
    :return: (格式是否合法, 提示信息)
    """
    # 用户名校验：非空 + 长度3-20位
    if not username.strip():
        return False, "用户名不能为空！"
    if len(username) < 3 or len(username) > 20:
        return False, "用户名长度需在3-20位之间！"
    
    # 密码校验：非空 + 长度6-16位 + 包含字母和数字
    if not password.strip():
        return False, "密码不能为空！"
    if len(password) < 6 or len(password) > 16:
        return False, "密码长度需在6-16位之间！"
    if not (any(char.isalpha() for char in password) and any(char.isdigit() for char in password)):
        return False, "密码需同时包含字母和数字！"
    
    return True, "输入格式合法"

def user_login(username: str, password: str) -> tuple[bool, str]:
    """
    核心登录验证函数
    :param username: 输入的用户名
    :param password: 输入的密码
    :return: (登录是否成功, 登录结果提示)
    """
    # 第一步：先校验输入格式
    format_valid, format_msg = check_input_format(username, password)
    if not format_valid:
        return False, format_msg
    
    # 第二步：校验账号密码是否匹配（模拟数据库查询）
    if username in VALID_USERS:
        if VALID_USERS[username] == password:
            return True, f"登录成功！欢迎你，{username}！"
        else:
            return False, "密码错误，请重新输入！"
    else:
        return False, "用户名不存在，请检查后重试！"

# 测试代码（运行文件时执行）
if __name__ == "__main__":
    print("=" * 30)
    print("         用户登录系统（实验1测试）")
    print("=" * 30)
    
    # 接收用户输入
    input_username = input("请输入用户名：")
    input_password = input("请输入密码：")
    
    # 执行登录并输出结果
    login_success, login_msg = user_login(input_username, input_password)
    print("\n" + "=" * 30)
    print(f"登录结果：{login_msg}")
    print("=" * 30)