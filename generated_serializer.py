import struct


class DaneUzytkownikaSerializer:
    @staticmethod
    def serialize(data):
        result = b""

        
        
        result += struct.pack("!i", data["id"])
        
        
        
        result += struct.pack("!i", data["wiek"])
        
        
        
        encoded_imie = data["imie"].encode("utf-8")
        result += struct.pack("!i", len(encoded_imie))
        result += encoded_imie
        
        
        
        encoded_email = data["email"].encode("utf-8")
        result += struct.pack("!i", len(encoded_email))
        result += encoded_email
        
        

        return result

    @staticmethod
    def deserialize(binary_data):
        offset = 0
        data = {}

        
        
        data["id"] = struct.unpack_from("!i", binary_data, offset)[0]
        offset += 4
        
        
        
        data["wiek"] = struct.unpack_from("!i", binary_data, offset)[0]
        offset += 4
        
        
        
        length_imie = struct.unpack_from("!i", binary_data, offset)[0]
        offset += 4
        data["imie"] = binary_data[offset:offset + length_imie].decode("utf-8")
        offset += length_imie
        
        
        
        length_email = struct.unpack_from("!i", binary_data, offset)[0]
        offset += 4
        data["email"] = binary_data[offset:offset + length_email].decode("utf-8")
        offset += length_email
        
        

        return data