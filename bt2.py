# (1) Phân tích giải pháp

# Netflix không thích chuyện ai đó sửa thẳng gói Premium bằng một dòng:

# account.plan = "Premium"

# rồi tận hưởng phim 4K miễn phí như thể phòng kế toán không tồn tại. Vì vậy OOP và Encapsulation được dùng để bảo vệ dữ liệu.

# Thiết kế class NetflixAccount
# Class Attributes
# platform_name = "Netflix"
# max_profiles = 5

# Đây là thuộc tính chung cho toàn hệ thống.

# platform_name: tên nền tảng.
# max_profiles: số lượng profile tối đa của mọi tài khoản.
# Instance Attributes

# Mỗi đối tượng có:

# email
# __password
# __plan
# profiles

# Trong đó:

# Private Attributes (Name Mangling)
# self.__password
# self.__plan

# Hai thuộc tính này được giấu bằng __.

# Python thực tế sẽ đổi thành:

# self._NetflixAccount__password
# self._NetflixAccount__plan

# nhằm tránh việc bên ngoài truy cập trực tiếp:

# account.__password
# account.__plan
# Property
# password
# Getter
# @property
# def password(self):
#     return "********"

# Người dùng xem mật khẩu chỉ thấy:

# ********
# Setter
# @password.setter

# Kiểm tra:

# Độ dài ≥ 6 ký tự.
# Nếu ngắn hơn:
# raise ValueError("Password is too short")
# plan

# Chỉ có getter:

# @property
# def plan(self):
#     return self.__plan

# Không có setter.

# Việc đổi gói cước bắt buộc phải thông qua:

# upgrade_plan()
# Phân biệt Method
# Static Method
# @staticmethod
# validate_email()

# Dùng để kiểm tra email:

# Không dùng self
# Không dùng cls
# Chỉ xử lý dữ liệu đầu vào

# Trả về:

# True
# False
# Class Method
# @classmethod
# update_max_profiles()

# Thay đổi:

# cls.max_profiles

# Ví dụ:

# Ban đầu:

# max_profiles = 5

# Admin đổi:

# NetflixAccount.update_max_profiles(7)

# Tất cả account cũ và mới đều lập tức áp dụng giới hạn mới.

# (2) Code Python hoàn chỉnh
class NetflixAccount:
    """
    Netflix Account Manager
    Demonstrate OOP concepts:
    - Encapsulation
    - Property
    - Static Method
    - Class Method
    """

    # Class attributes
    platform_name = "Netflix"
    max_profiles = 5

    def __init__(self, email):
        self.email = email
        self.__password = ""
        self.__plan = "Basic"
        self.profiles = []

    # ================= PROPERTY =================
    @property
    def password(self):
        """
        Getter for password.
        Hide the real password from users.
        """
        return "********"

    @password.setter
    def password(self, new_password):
        """
        Setter for password.
        Password length must be at least 6 characters.
        """
        if len(new_password) < 6:
            raise ValueError("Password is too short")

        self.__password = new_password

    @property
    def plan(self):
        """
        Read-only property.
        Prevent changing plan directly.
        """
        return self.__plan

    # ================= STATIC METHOD =================
    @staticmethod
    def validate_email(email):
        """
        Validate email format.
        Must contain '@' and '.'
        """
        return "@" in email and "." in email

    # ================= CLASS METHOD =================
    @classmethod
    def update_max_profiles(cls, new_limit):
        cls.max_profiles = new_limit

    # ================= INSTANCE METHODS =================
    def add_profile(self, profile_name):
        """
        Add profile to account.
        """
        if len(self.profiles) >= NetflixAccount.max_profiles:
            print("Đã đạt giới hạn số lượng Profile trên tài khoản này")
            return

        self.profiles.append(profile_name)
        print("Thêm Profile thành công.")

    def upgrade_plan(self, new_plan):
        """
        Upgrade subscription plan.
        """
        available_plans = ["Basic", "Standard", "Premium"]

        if new_plan not in available_plans:
            print("Gói cước không hợp lệ.")
            return

        self.__plan = new_plan
        print(f"Nâng cấp thành công lên gói {new_plan}")

    def display_info(self):
        """
        Display account information.
        """
        print("\n===== ACCOUNT INFORMATION =====")
        print("Platform:", NetflixAccount.platform_name)
        print("Email:", self.email)
        print("Password:", self.password)
        print("Plan:", self.plan)

        if self.profiles:
            print("Profiles:")
            for index, profile in enumerate(self.profiles, start=1):
                print(f"{index}. {profile}")
        else:
            print("Profiles: []")


# ================= MAIN PROGRAM =================
current_account = None

while True:
    print("\n===== NETFLIX ACCOUNT MANAGER =====")
    print("1. Register Account")
    print("2. View Account")
    print("3. Add Profile")
    print("4. Upgrade Plan")
    print("5. Update Netflix Policy")
    print("6. Exit")
    print("===================================")

    choice = input("Choose (1-6): ")

    # ========= REGISTER =========
    if choice == "1":

        while True:
            email = input("Enter email: ")

            if NetflixAccount.validate_email(email):
                break

            print("Email không hợp lệ, vui lòng chứa ký tự '@' và '.'")

        current_account = NetflixAccount(email)

        while True:
            password = input("Enter password: ")

            try:
                current_account.password = password
                break

            except ValueError as e:
                print(e)

        print("Đăng ký tài khoản thành công!")

    # ========= VIEW ACCOUNT =========
    elif choice == "2":

        if current_account is None:
            print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
        else:
            current_account.display_info()

    # ========= ADD PROFILE =========
    elif choice == "3":

        if current_account is None:
            print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            continue

        profile_name = input("Enter profile name: ")
        current_account.add_profile(profile_name)

    # ========= UPGRADE PLAN =========
    elif choice == "4":

        if current_account is None:
            print("Vui lòng đăng ký tài khoản trước (Chức năng 1)")
            continue

        print("\nAvailable Plans")
        print("1. Basic")
        print("2. Standard")
        print("3. Premium")

        option = input("Choose plan: ")

        if option == "1":
            current_account.upgrade_plan("Basic")

        elif option == "2":
            current_account.upgrade_plan("Standard")

        elif option == "3":
            current_account.upgrade_plan("Premium")

        else:
            print("Lựa chọn không hợp lệ.")

    # ========= UPDATE POLICY =========
    elif choice == "5":

        try:
            new_limit = int(input("Enter new profile limit: "))

            if new_limit <= 0:
                print("Giới hạn phải lớn hơn 0.")
            else:
                NetflixAccount.update_max_profiles(new_limit)
                print(
                    f"Đã cập nhật giới hạn Profile toàn hệ thống thành {NetflixAccount.max_profiles}"
                )

        except ValueError:
            print("Vui lòng nhập số nguyên.")

    # ========= EXIT =========
    elif choice == "6":
        print("Thank you for using Netflix Account Manager!")
        break

    else:
        print("Lựa chọn không hợp lệ.")