user ={ 
    'user1': {
            'name': 'John Doe',
            'age': 30,
            'city': 'New York'
           }, 
    'user2': {
                'name': 'Jane Smith',
                'age': 25,
                'city': 'Los Angeles'
            }, 
    'user3' : {
                'name': 'Alice Johnson',
                'age': 35,
                'city': 'Chicago'

            }
}
print(user.items())

for userid, details in user.items():
    print ('USER ID: ' + userid)  # This will print the user id
    print('NAME IS: ' + details['name'])  # This will print the name of users
    print ('AGE IS: ' + str(details['age']))  # This will print the age of users
    print('\n')
