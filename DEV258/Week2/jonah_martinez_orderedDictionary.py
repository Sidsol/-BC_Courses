#Assignment: orderDictionary.py Implement OrdereDictionary
#Class: DEV 258
#Date: 01/05/2025
#Author: Jonah Martinez
#Description: Program to define an OrderedDictionary class and some client code

class OrderedDictionary:
    """Class holding a dictionary with the properties:
    1.	The keys of the dictionary have to be strings
    2.	When items are added to the dictionary, their order of insertion is remembered and when an iterator is created to iterate over the items, it should iterate in the same order as the keys were added.
    3.	Updating the value for a key doesn’t change its order, however removing and adding back a key changes its order (on insertion it will be added at the end)
    4.	If the dictionary is indexed using an integer, it is treated as the index of the key insertion. So myOrderedDictionary[0] will give the value for the oldest key, myOrderedDictionary[1] will give value for the second oldest key inserted, etc.
    """

    # Initialize empty dictionary and list
    def __init__(self):
        self.__dictionary = {}
        self.__listOfKeys = []

    def __getitem__(self, index):
        # Check if index is int, if true: get the key from the list of keys at index position and return the correct value from the dictionary
        if isinstance(index, int):
            if 0 <= index < len(self.__listOfKeys):
                key = self.__listOfKeys[index]
                return self.__dictionary[key]
            else:
                raise IndexError("list index is out of range")
        # Check if index is str, if true: return the corresponding value from the dictionary
        elif isinstance(index, str):
            if index in self.__dictionary:
                return self.__dictionary[index]
            else:
                raise KeyError(f"Index {index} not a valid Key")
        else:
            raise ValueError("Invalid index type, should be str or int")

    def __setitem__(self, index, value):
        # Check if index is int, if true: get the key from the list of keys at index position and set the correct value in the dictionary
        if isinstance(index, int):
             # Update existing key by integer index
            if 0 <= index < len(self.__listOfKeys):
                key = self.__listOfKeys[index]
                self.__dictionary[key] = value
            else:
                raise IndexError("list index is out of range")
        # Check if index is str, if true: update the corresponding value from the dictionary
        elif isinstance(index, str):
            # Add or update by string key
            if index not in self.__dictionary:
                self.__listOfKeys.append(index)
            self.__dictionary[index] = value
        else:
            raise ValueError("Index must be a string or integer")

    def pop(self, index):
        if isinstance(index, int):
            # Remove by integer index
            if 0 <= index < len(self.__listOfKeys):
                key = self.__listOfKeys[index]
                self.__listOfKeys.remove(key)
                return self.__dictionary.pop(key)
            else:
                raise IndexError("list index is out of range")
        elif isinstance(index, str):
            # Remove by string key
            if index in self.__dictionary:
                self.__listOfKeys.remove(index)
                return self.__dictionary.pop(index)
            else:
                raise KeyError(f"Index {index} not a valid Key")
        else:
            raise ValueError("Invalid index type, should be str or int")

    # Return the len of the underlying dictionary
    def __len__(self):
        return len(self.__dictionary)

    # Return the iterator of the listOfKeys
    def __iter__(self):
        return iter(self.__listOfKeys)

    # Returns a view object of the keys that is an iterable
    def keys(self):
        return list(self.__listOfKeys)

    # Return an iterator over the values of the dictionary
    def values(self):
        for key in self.__listOfKeys:
            yield self.__dictionary[key]

    # Return an iterator over the key, value pairs in insertion order
    def items(self):
        for key in self.__listOfKeys:
            yield (key, self.__dictionary[key])

def main():
    sep = "-" * 50
    d = OrderedDictionary()
    # Add three key-value pairs
    d["a"] = 1
    d["b"] = 2
    d["c"] = 3
    d["d"] = 4

    print("len(d):", len(d))
    print("d[1]: ", d[1])  # Should print 2

    # Update value for key 'b'
    print("Updating d['b'] = 8...")
    d["b"] = 8
    print("d[1]: ", d[1])  # Should print 8
    print(sep)
    print("updating with integer index d[0] = 0. Should update d['a']")
    d[0] = 0  # update using integer index. Should update d['a']
    print("d['a']: ", d["a"])  # Should print 0
    print(sep)
    # iterate using __iter__ method
    print("Iterating ...")
    for m in d:
        print(m, end=",")
    print("\n" + sep)

    # iterate using keys() method
    print("Iterating using keys()...")
    for m in d.keys():
        print(m, end=",")
    print("\n" + sep)

    # removing 'b'
    print("Removing 'b'...pop('b')")
    print(d.pop("b"))  # should print 8
    print(sep)
    # iterate using values() method
    print("Iterating using values()...")
    for m in d.values():
        print(m, end=",")
    print("\n" + sep)

    # adding 'b' again
    print("adding 'b' again d['b'] = 10")
    d["b"] = 10
    print(sep)
    # removing 'd'
    print("Removing key 'd'...pop(2)")
    print(d.pop(2))  # should print 4
    print(sep)
    # iterate using items() method
    print("Iterating using items()...")
    for m in d.items():
        print(m, end=",")
    print("\n" + sep)

    try:
        print("Trying d[3.0] = 5...")
        d[3.0] = 5  # should raise ValueError
    except Exception as e:
        print(e)
    print(sep)
    try:
        print("Trying d[5]....")
        print(d[5])  # should raise IndexError
    except Exception as e:
        print(e)
    print(sep)
    try:
        print("Trying pop[3.1412]....")
        print(d.pop(3.1412))  # should raise ValueError
    except Exception as e:
        print(e)
    print(sep)


if __name__ == "__main__":
    main()
