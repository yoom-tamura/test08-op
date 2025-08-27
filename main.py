# main.py

def get_user_info(user_id):
    """
    ユーザーIDに基づいてユーザー情報を取得する（ダミー関数）
    """
    users = {
        1: {"name": "Alice", "age": 25, "status": "active"},
        2: {"name": "Bob", "age": 30, "status": "inactive"},
        3: {"name": "Charlie", "age": 35, "status": "active"},
    }
    return users.get(user_id)

def get_active_users_from_list(user_list):
    """
    ユーザーのリストからアクティブなユーザーの名前を抽出する
    """
    active_users = []
    for user_id in user_list:
        user_info = get_user_info(user_id)
        if user_info is not None:
            if user_info["status"] == "active":
                active_users.append(user_info["name"])
    return active_users

if __name__ == "__main__":
    all_user_ids = [1, 2, 3, 4] # 存在しないIDも含む
    
    # 処理1: アクティブユーザーを取得
    active_names = get_active_users_from_list(all_user_ids)
    print(f"Active users: {active_names}")

    # 処理2: 全ユーザーの年齢の合計を計算（非効率な方法）
    total_age = 0
    for i in all_user_ids:
        info = get_user_info(i)
        if info:
            total_age += info["age"]
    print(f"Total age of all users: {total_age}")
