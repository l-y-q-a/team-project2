VALID_USERS = {
    "admin": "Admin@123",
    "user01": "User123456",
    "test02": "Test@6789"}
def check_input_format(username, password):
    # 用户名校验
    if not username.strip() or len(username) < 3 or len(username) > 20:
        return False, "用户名需为3-20位非空字符"
    # 密码校验
    if not password.strip() or len(password) < 6 or len(password) > 16:
        return False, "密码需为6-16位非空字符"
    if not (any(c.isalpha() for c in password) and any(c.isdigit() for c in password)):
        return False, "密码需同时包含字母和数字"
    return True, "格式合法"
def user_login(username, password):
    # 先校验格式
    format_ok, msg = check_input_format(username, password)
    if not format_ok:
        return False, msg
    # 再校验账号密码
    if username not in VALID_USERS:
        return False, "用户名不存在"
    if VALID_USERS[username] != password:
        return False, "密码错误"
    return True, f"登录成功！欢迎{username}！"
# 测试运行if __name__ == "__main__":
    print("="*30 + "\n      用户登录系统\n" + "="*30)
    username = input("请输入用户名：")
    password = input("请输入密码：")
    success, result = user_login(username, password)
print(f"\n登录结果：{result}\n" + "="*30)