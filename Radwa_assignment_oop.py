
import copy

class DeliveryAddress:

    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number}, {self.street}, {self.city}"


class Shipment:

    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self._tracking_code = tracking_code
        self._description = description
        self._weight = weight
        self._delivery_fee = delivery_fee
        self._destination = destination

    
    @property
    def tracking_code(self):
        return self._tracking_code

   
    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if isinstance(value, str) and value.strip():
            self._description = value
        else:
            print("Invalid description!")

   
    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if isinstance(value, (int, float)) and value > 0:
            self._weight = value
        else:
            print("Invalid weight!")


    @property
    def delivery_fee(self):
        return self._delivery_fee

    @delivery_fee.setter
    def delivery_fee(self, value):
        raise AttributeError("DeliveryFee cannot be changed directly!")

    
    @property
    def destination(self):
        return self._destination

    @destination.setter
    def destination(self, value):
        if isinstance(value, DeliveryAddress):
            self._destination = value

   
    @property
    def estimated_cost(self):
        return self._delivery_fee + (self._weight * 5)

   
    def update_delivery_fee(self, new_fee):
        if new_fee > 0:
            self._delivery_fee = new_fee
        else:
            print("Invalid delivery fee!")

    
    def print_shipment(self):
        print("\n========== Shipment Information ==========")
        print("Tracking Code:", self.tracking_code)
        print("Description:", self.description)
        print("Weight:", self.weight)
        print("Delivery Fee:", self.delivery_fee)
        print("Destination:", self.destination.get_full_address())
        print("Estimated Cost:", self.estimated_cost)
        print("==========================================\n")


class DeliveryCenter:

    def __init__(self):
        self.__shipments = [None] * 10

   
    def __getitem__(self, index):
        if 0 <= index < 10:
            return self.__shipments[index]
        return None

   
    def __setitem__(self, index, shipment):
        if 0 <= index < 10:
            self.__shipments[index] = shipment

    # AddShipment Method
    def add_shipment(self, shipment):
        for i in range(10):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True

        return False

def main():

    center = DeliveryCenter()

    print("========================================")
    print("     SMART DELIVERY MANAGEMENT SYSTEM")
    print("========================================")

    
    for i in range(3):

        print(f"\nEnter Information for Shipment {i + 1}")

        tracking_code = input("Enter Tracking Code: ")
        description = input("Enter Description: ")
        weight = float(input("Enter Weight: "))
        delivery_fee = float(input("Enter Delivery Fee: "))

        print("\nEnter Destination Address:")
        city = input("Enter City: ")
        street = input("Enter Street: ")
        building_number = int(input("Enter Building Number: "))

        destination = DeliveryAddress(city, street, building_number)

        shipment = Shipment(
            tracking_code,
            description,
            weight,
            delivery_fee,
            destination
        )

        if center.add_shipment(shipment):
            print("Shipment added successfully!")
        else:
            print("Delivery Center is full!")

  
    print("\n========== All Shipments ==========")

    for i in range(3):
        shipment = center[i]

        if shipment is not None:
            shipment.print_shipment()

    
    search_code = input("\nEnter Tracking Code to Search: ")

    found = False

    for i in range(10):
        shipment = center[i]

        if shipment is not None:
            if shipment.tracking_code == search_code:
                shipment.print_shipment()
                found = True
                break

    if not found:
        print("Shipment not found.")


    print("\n========== Address Copy Behavior ==========")

    address1 = DeliveryAddress("Cairo", "Nasr City", 15)

    address2 = copy.copy(address1)

    address2.city = "Giza"

    print("Original Address:", address1.get_full_address())
    print("Copied Address:", address2.get_full_address())

if __name__ == "__main__":
    main()
