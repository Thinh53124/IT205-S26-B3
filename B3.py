"""
PHÂN TÍCH GIẢI PHÁP

1. Cấu trúc kế thừa

- Champion là lớp trừu tượng (ABC) chứa các
  thuộc tính và hành vi chung của mọi quân cờ.

- Warrior và Mage kế thừa Champion thông qua
  cơ chế Inheritance và sử dụng super() để
  tái sử dụng constructor của lớp cha.

2. Tính Đa hình (Polymorphism)

- Các lớp Warrior và Mage cùng cài đặt:

    calculate_skill_damage()

- Tuy cùng tên hàm nhưng mỗi hệ tướng có
  cách tính sát thương kỹ năng khác nhau.

- Điều này giúp hệ thống dễ dàng mở rộng
  thêm các hệ tướng mới mà không cần sửa
  logic hiện có.

3. Nạp chồng toán tử

- __add__ cho phép dùng toán tử + để cộng
  chiến lực giữa các quân cờ hoặc cộng dồn
  với số nguyên/số thực khi tính tổng đội hình.

- __gt__ cho phép dùng toán tử > để so sánh
  trực tiếp sức mạnh giữa hai quân cờ.

4. Xử lý dữ liệu

- Champion không thể khởi tạo trực tiếp nhờ ABC.

- HP hoặc ATK nhỏ hơn hoặc bằng 0 sẽ tự động
  chuyển về giá trị mặc định là 100.

- Kiểm tra trùng mã tướng khi thêm mới.

- Nếu mã tướng không tồn tại, hệ thống thông báo
  lỗi và tiếp tục chạy mà không bị crash.

- Sử dụng try-except để xử lý lỗi nhập liệu.
"""

from abc import ABC, abstractmethod


class Champion(ABC):
    """Lớp trừu tượng đại diện cho quân cờ."""

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk
    ):
        self.champion_id = champion_id
        self.name = name
        self.base_hp = (
            base_hp if base_hp > 0 else 100
        )
        self.base_atk = (
            base_atk if base_atk > 0 else 100
        )

    @abstractmethod
    def calculate_skill_damage(self):
        """Tính sát thương kỹ năng."""
        pass

    def get_combat_power(self):
        """Tính chiến lực."""
        return (
            self.base_hp
            + self.calculate_skill_damage()
        )

    def __add__(self, other):
        if isinstance(other, Champion):
            return (
                self.get_combat_power()
                + other.get_combat_power()
            )

        if isinstance(other, (int, float)):
            return (
                self.get_combat_power()
                + other
            )

        return NotImplemented

    def __gt__(self, other):
        return (
            self.get_combat_power()
            > other.get_combat_power()
        )


class Warrior(Champion):
    """Lớp Warrior."""

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        shield_bonus
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.shield_bonus = shield_bonus

    def calculate_skill_damage(self):
        return (
            self.base_atk * 2
            + self.shield_bonus
        )


class Mage(Champion):
    """Lớp Mage."""

    def __init__(
        self,
        champion_id,
        name,
        base_hp,
        base_atk,
        ability_power
    ):
        super().__init__(
            champion_id,
            name,
            base_hp,
            base_atk
        )

        self.ability_power = ability_power

    def calculate_skill_damage(self):
        return (
            self.base_atk
            * self.ability_power
        )


def find_champion(
    champion_pool,
    champion_id
):
    """Tìm quân cờ theo mã."""
    for champion in champion_pool:
        if champion.champion_id == champion_id:
            return champion

    return None


def show_champions(
    champion_pool
):
    """Hiển thị bể tướng."""

    print(
        "\n--- DANH SÁCH QUÂN CỜ "
        "TRONG BỂ TƯỚNG ---"
    )

    print(
        f"{'Mã':<8}"
        f"{'Tên tướng':<20}"
        f"{'Hệ':<12}"
        f"{'HP':<8}"
        f"{'ATK':<8}"
        f"{'Chỉ số riêng':<20}"
        f"{'Chiến lực'}"
    )

    print("-" * 90)

    for champion in champion_pool:

        if isinstance(champion, Warrior):
            role = "Warrior"
            extra = (
                f"Armor: "
                f"{champion.shield_bonus}"
            )

        else:
            role = "Mage"
            extra = (
                f"Mana: "
                f"{champion.ability_power}"
            )

        print(
            f"{champion.champion_id:<8}"
            f"{champion.name:<20}"
            f"{role:<12}"
            f"{champion.base_hp:<8}"
            f"{champion.base_atk:<8}"
            f"{extra:<20}"
            f"{champion.get_combat_power():.0f}"
        )


def add_champion(
    champion_pool
):
    """Thêm quân cờ mới."""

    try:
        champion_type = input(
            "\n1. Warrior\n"
            "2. Mage\n"
            "Chọn hệ: "
        )

        champion_id = input(
            "Nhập mã tướng: "
        ).strip()

        if find_champion(
            champion_pool,
            champion_id
        ):
            print(
                "Mã tướng đã tồn tại!"
            )
            return

        name = input(
            "Nhập tên tướng: "
        )

        hp = int(
            input("Nhập HP: ")
        )

        atk = int(
            input("Nhập ATK: ")
        )

        if champion_type == "1":

            armor = int(
                input(
                    "Nhập Armor: "
                )
            )

            champion = Warrior(
                champion_id,
                name,
                hp,
                atk,
                armor
            )

        elif champion_type == "2":

            ap = float(
                input(
                    "Nhập Mana: "
                )
            )

            champion = Mage(
                champion_id,
                name,
                hp,
                atk,
                ap
            )

        else:
            print(
                "Lựa chọn không hợp lệ!"
            )
            return

        champion_pool.append(
            champion
        )

        print(
            "\nThêm tướng thành công!"
        )

        print(
            f"Mã: "
            f"{champion.champion_id}"
            f" | Tên: "
            f"{champion.name}"
            f" | Chiến lực: "
            f"{champion.get_combat_power():.0f}"
        )

    except ValueError:
        print(
            "Dữ liệu nhập không hợp lệ!"
        )


def compare_champions(
    champion_pool
):
    """So sánh sức mạnh."""

    id1 = input(
        "Nhập mã tướng thứ nhất: "
    )

    id2 = input(
        "Nhập mã tướng thứ hai: "
    )

    champion1 = find_champion(
        champion_pool,
        id1
    )

    champion2 = find_champion(
        champion_pool,
        id2
    )

    if champion1 is None:
        print(
            f"Mã tướng {id1} "
            f"không hợp lệ!"
        )
        return

    if champion2 is None:
        print(
            f"Mã tướng {id2} "
            f"không hợp lệ!"
        )
        return

    if champion1 > champion2:

        print(
            f"{champion1.champion_id}"
            f" - {champion1.name}"
            f" mạnh hơn "
            f"{champion2.champion_id}"
            f" - {champion2.name}"
        )

    else:

        print(
            f"{champion2.champion_id}"
            f" - {champion2.name}"
            f" mạnh hơn "
            f"{champion1.champion_id}"
            f" - {champion1.name}"
        )


def calculate_team_power(
    champion_pool
):
    """Tính chiến lực đội hình."""

    raw_ids = input(
        "Nhập danh sách mã tướng: "
    )

    champion_ids = [
        item.strip()
        for item in raw_ids.split(",")
    ]

    total_power = 0

    print(
        "\nDanh sách đội hình:"
    )

    index = 1

    for champion_id in champion_ids:

        champion = find_champion(
            champion_pool,
            champion_id
        )

        if champion is None:

            print(
                f"Mã tướng "
                f"{champion_id} "
                f"không hợp lệ, "
                f"bỏ qua!"
            )

            continue

        print(
            f"{index}. "
            f"{champion.champion_id}"
            f" - {champion.name}"
            f" | Chiến lực: "
            f"{champion.get_combat_power():.0f}"
        )

        total_power = (
            champion
            + total_power
        )

        index += 1

    print(
        f"\nTổng chiến lực "
        f"đội hình: "
        f"{total_power:.0f}"
    )

def main():
    champion_pool = [
        Warrior(
            "WAR01",
            "Rikkei Knight",
            1200,
            300,
            150
        ),

        Warrior(
            "WAR02",
            "Steel Guardian",
            1500,
            250,
            200
        ),

        Mage(
            "MAG01",
            "Rikkei Wizard",
            800,
            500,
            2.0
        )
    ]

    while True:
        print(
        """===== RIKKEI RPG AUTO-BATTLER =====
1. Hiển thị bể tướng
2. Thêm quân cờ mới
3. So sánh 2 quân cờ
4. Tính tổng chiến lực đội hình
5. Thoát"""
        )
        choice = input(
            "Chọn chức năng: "
        )

        match choice:

            case "1":
                show_champions(
                    champion_pool
                )

            case "2":
                add_champion(
                    champion_pool
                )

            case "3":
                compare_champions(
                    champion_pool
                )

            case "4":
                calculate_team_power(
                    champion_pool
                )

            case "5":
                print(
                    "\nCảm ơn bạn đã "
                    "sử dụng Rikkei RPG "
                    "- Auto-Battler Manager!"
                )
                break

            case _:
                print(
                    "Lựa chọn "
                    "không hợp lệ!"
                )

if __name__ == "__main__":
    main()