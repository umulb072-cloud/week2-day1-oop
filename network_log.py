class NetworkLog:
    def __init__(self, ip_address, timestamp, protocol, status):
        self.ip_address = ip_address
        self.timestamp = timestamp
        self.protocol = protocol
        self.status = status

    def display_log(self):
        print("IP Address:", self.ip_address)
        print("Timestamp:", self.timestamp)
        print("Protocol:", self.protocol)
        print("Status:", self.status)


# Creating an object
log1 = NetworkLog(
    "192.168.1.10",
    "2026-08-07 10:30",
    "TCP",
    "Success"
)

log1.display_log()


# Child class - Inheritance
class TelecomLog(NetworkLog):
    def show_type(self):
        print("Log Type: Telecom Network Log")


telecom_log = TelecomLog(
    "10.0.0.5",
    "2026-08-07 12:00",
    "5G",
    "Success"
)

telecom_log.display_log()
telecom_log.show_type()


# Encapsulation
class SecureNetworkLog:
    def __init__(self, ip_address, status):
        self.ip_address = ip_address
        self.__status = status

    def get_status(self):
        return self.__status


secure_log = SecureNetworkLog(
    "192.168.1.50",
    "Success"
)

print("Secure IP Address:", secure_log.ip_address)
print("Secure Status:", secure_log.get_status())

class WiFiLog(NetworkLog):
    def show_type(self):
        print("Log Type: WiFi Network")


class MobileLog(NetworkLog):
    def show_type(self):
        print("Log Type: Mobile Network")


wifi = WiFiLog(
    "192.168.1.15",
    "2026-08-07 13:00",
    "WiFi",
    "Success"
)

mobile = MobileLog(
    "10.0.0.8",
    "2026-08-07 14:00",
    "4G",
    "Failed"
)


wifi.show_type()
mobile.show_type()