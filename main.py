from abc import ABC, abstractmethod


class BaseVehicle(ABC):
    def __init__(self):
        self.__odometer = 0

    @property
    def odometer(self):
        return self.__odometer

    def drive(self, distance):
        if distance > 0:
            self.__odometer += distance
        else:
            print("Lỗi: quãng đường phải > 0!")

    def __lt__(self, other):
        return self.odometer < other.odometer

    @staticmethod
    def validate_license_plate(plate):
        return len(plate) == 9 and plate.startswith("29")

    @abstractmethod
    def calculate_efficiency(self):
        pass


class AutonomousFeature:
    def calculate_efficiency(self):
        return 95.0


class ElectricBus(BaseVehicle):
    def calculate_efficiency(self):
        result = 100 - (self.odometer * 0.005)

        if result < 50:
            return 50.0
        return result


class RoboBus(ElectricBus, AutonomousFeature):
    def __init__(self, plate):
        super().__init__()
        self.plate = plate

    def calculate_efficiency(self):
        e1 = ElectricBus.calculate_efficiency(self)
        e2 = AutonomousFeature.calculate_efficiency(self)

        return (e1 + e2) / 2


def menu():
    current_vehicle = None

    while True:
        print("\n=== SMART TRANSIT MENU ===")
        print("1. Khởi tạo RoboBus")
        print("2. Vận hành xe")
        print("0. Thoát")

        choice = input("Chọn chức năng (0-2): ")

        match choice:

            case "1":
                while True:
                    plate = input("Nhập biển số xe: ")

                    if BaseVehicle.validate_license_plate(plate):
                        current_vehicle = RoboBus(plate)

                        print("\n[OK] Khởi tạo RoboBus thành công!")

                        print("[MRO]:")
                        for cls in RoboBus.__mro__:
                            print(cls.__name__, end=" -> ")
                        print("object")
                        break
                    else:
                        print("Biển số không hợp lệ, nhập lại!")

            case "2":
                if current_vehicle is None:
                    print("Chưa có xe nào được khởi tạo!")
                    continue

                try:
                    distance = float(input("Nhập số km chạy: "))

                    current_vehicle.drive(distance)

                    eff = current_vehicle.calculate_efficiency()

                    print("\n[Cập nhật thành công]")
                    print(f"Odometer: {current_vehicle.odometer:.0f} km")
                    print(f"Efficiency: {eff:.1f}%")

                except ValueError:
                    print("Dữ liệu không hợp lệ!")

            case "0":
                print("Thoát chương trình!")
                break

            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == "__main__":
    menu()