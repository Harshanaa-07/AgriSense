DISTRICT_COORDINATES = {
    "Ariyalur": {
        "latitude": 11.1401,
        "longitude": 79.0786
    },
    "Chengalpattu": {
        "latitude": 12.6819,
        "longitude": 79.9888
    },
    "Chennai": {
        "latitude": 13.0827,
        "longitude": 80.2707
    },
    "Coimbatore": {
        "latitude": 11.0168,
        "longitude": 76.9558
    },
    "Cuddalore": {
        "latitude": 11.7480,
        "longitude": 79.7714
    },
    "Dharmapuri": {
        "latitude": 12.1211,
        "longitude": 78.1582
    },
    "Dindigul": {
        "latitude": 10.3624,
        "longitude": 77.9695
    },
    "Erode": {
        "latitude": 11.3410,
        "longitude": 77.7172
    },
    "Kallakurichi": {
        "latitude": 11.7380,
        "longitude": 78.9630
    },
    "Kancheepuram": {
        "latitude": 12.8342,
        "longitude": 79.7036
    },
    "Kanniyakumari": {
        "latitude": 8.0883,
        "longitude": 77.5385
    },
    "Karur": {
        "latitude": 10.9601,
        "longitude": 78.0766
    },
    "Krishnagiri": {
        "latitude": 12.5186,
        "longitude": 78.2137
    },
    "Madurai": {
        "latitude": 9.9252,
        "longitude": 78.1198
    },
    "Mayiladuthurai": {
        "latitude": 11.1018,
        "longitude": 79.6522
    },
    "Nagapattinam": {
        "latitude": 10.7672,
        "longitude": 79.8449
    },
    "Namakkal": {
        "latitude": 11.2194,
        "longitude": 78.1677
    },
    "Nilgiris": {
        "latitude": 11.4102,
        "longitude": 76.6950
    },
    "Perambalur": {
        "latitude": 11.2320,
        "longitude": 78.8807
    },
    "Pudukkottai": {
        "latitude": 10.3833,
        "longitude": 78.8001
    },
    "Ramanathapuram": {
        "latitude": 9.3639,
        "longitude": 78.8395
    },
    "Ranipet": {
        "latitude": 12.9249,
        "longitude": 79.3333
    },
    "Salem": {
        "latitude": 11.6643,
        "longitude": 78.1460
    },
    "Sivaganga": {
        "latitude": 9.8433,
        "longitude": 78.4809
    },
    "Tenkasi": {
        "latitude": 8.9590,
        "longitude": 77.3152
    },
    "Thanjavur": {
        "latitude": 10.7870,
        "longitude": 79.1378
    },
    "Theni": {
        "latitude": 10.0104,
        "longitude": 77.4768
    },
    "Thoothukudi": {
        "latitude": 8.7642,
        "longitude": 78.1348
    },
    "Tiruchirappalli": {
        "latitude": 10.7905,
        "longitude": 78.7047
    },
    "Tirunelveli": {
        "latitude": 8.7139,
        "longitude": 77.7567
    },
    "Tirupathur": {
        "latitude": 12.4967,
        "longitude": 78.5730
    },
    "Tiruppur": {
        "latitude": 11.1085,
        "longitude": 77.3411
    },
    "Tiruvallur": {
        "latitude": 13.1433,
        "longitude": 79.9089
    },
    "Tiruvannamalai": {
        "latitude": 12.2253,
        "longitude": 79.0747
    },
    "Tiruvarur": {
        "latitude": 10.7727,
        "longitude": 79.6368
    },
    "Vellore": {
        "latitude": 12.9165,
        "longitude": 79.1325
    },
    "Viluppuram": {
        "latitude": 11.9401,
        "longitude": 79.4861
    },
    "Virudhunagar": {
        "latitude": 9.5680,
        "longitude": 77.9624
    }
}


def get_district_coordinates(district):
    return DISTRICT_COORDINATES.get(district)