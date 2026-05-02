# # #Aliasig it is concept where we can assign a new name to an existing type.
# # #  It is used to create more readable and meaningful code by giving a descriptive name to a type that may be complex or not immediately clear.
# # # In Python, we can create an alias for a type using the 'typing' module. For example:
# # a = "haseeb"
# # b = a
# # print(b) 
# # # In this example, we have created an alias 'b' for the string 'a'. Now, both 'a' and 'b' refer to the same string value "haseeb".
# # #  This can be useful for improving code readability and making it easier to understand the purpose of a variable or type.
# # id(a)  # This will give the memory address of the string "haseeb"
# # id(b)  # This will give the same memory address as 'a' since 'b' is an alias for 'a'

# # we sued the concept of aliasing to create a new name for an existing type. 
# # In this case, we can create an alias for the 'str' type to make our code more readable. For example:
# # from typing import NewType

# # UserId = NewType('UserId', int) 
# # # In this example, we have created a new type called 'UserId' which is an alias for the 'int' type.
# # # Now we can use 'UserId' in our code to indicate that a variable is meant to represent a user ID,
# # #  which can improve code readability and make it clearer what the variable is intended for. For example:
# # def get_user_name(user_id: UserId) -> str:
# #     # This function takes a UserId and returns the corresponding user name
# #     # For demonstration purposes, we'll just return a dummy name
# #     return "John Doe"
# # # Now we can call the function with a UserId
# # user_id = UserId(123)  # This creates a UserId instance with the value 123
# # user_name = get_user_name(user_id)  # This will call the function with the User ID and return "John Doe"
# # print(user_name)  # Output: John Doe
# # id (user_id)  # This will give the memory address of the UserId instance    
# # import sys
# # print(sys.getsizeof(user_id))  # This will give the size of the UserId instance


# #reference counting is a memory management technique used in programming languages to keep track of how many references 
# # point to a particular object in memory.
# #we are start from the very basics of reference counting in Python.
# #  In Python, every object has a reference count that keeps track of how many references point to that object.
# #  When the reference count of an object drops to zero, it means that there are no more references to that object,
# #  and it can be safely deallocated from memory.
# # Let's see how reference counting works in Python with a simple example:
# import sys
# a = [1, 2, 3] 
# # print(sys.getrefcount(a)) 
# b = a
# # print(sys.getrefcount(b))
# c = b
# # print(sys.getrefcount(c))
# # # In this example, we create a list 'a' and then assign it to 'b' and 'c'. Each time we assign 'a' to another variable,
# # #  the reference count increases.
# # # When we check the reference count using 'sys.getrefcount()', we can see that it reflects the number of references to the list object.
# # # When we delete the references, the reference count decreases: 
# # del b
# # print(sys.getrefcount(c))  # The reference count decreases by 1 after deleting 'b'
# del c   
# print(sys.getrefcount(a))  # The reference count decreases by 1 after deleting 'c'
# # When we delete 'b' and 'c', the reference count of the list object decreases.

# Garbage Collection
# Python also uses a garbage collector to automatically reclaim memory from objects that are no longer referenced.
#  The garbage collector runs periodically to identify and remove objects that are no longer accessible,
#  even if their reference count is not zero. This helps prevent memory leaks and ensures efficient memory management.
#free function is used to deallocate memory that was previously allocated for an object. In Python, we don't have direct access to the free function 
# like in lower-level programming languages such as C or C++. However, Python's garbage collector automatically handles memory management and deal
# location for us.
#example of how memory management works in Python:
import sys  
# a = [1, 2, 3]
# print(sys.getsizeof(a))  # This will give the size of the list object in bytes
# b = a   
# print(sys.getsizeof(b))  # This will give the same size as 'a' since 'b' is an alias for 'a'
# del a  # This will decrease the reference count of the list object
# print(sys.getsizeof(b))  # This will still give the same size as 'b'    
# # In this example, we create a list 'a' and then assign it to 'b'. Both 'a' and 'b' refer to the same list object in memory.
# # When we delete 'a', it decreases the reference count of the list object, but since 'b' still references it, the memory is not deallocated.
# # The garbage collector will eventually reclaim the memory when there are no more references to the list object.
# #here i wwrite a free up code of memory in python using the 'gc' module, which provides an interface to the garbage collector.
import gc
a = [1, 2, 3]
print(sys.getsizeof(a))  # This will give the size of the list object in bytes
b = a
print(sys.getsizeof(b))  # This will give the same size as 'a' since 'b' is an alias for 'a'
del a  # This will decrease the reference count of the list object
gc.collect()  # This will trigger the garbage collector to free up memory
print(sys.getsizeof(b))  # This will still give the same size as 'b' since 'b' still references the list object
# In this example, we create a list 'a' and assign it to 'b'.
# When we delete 'a', it decreases the reference count of the list object. We then call 'gc.collect()' to trigger the garbage collector to free up memory.
# However, since 'b' still references the list object, the memory is not deallocated, and the size of 'b' remains the same.
#today conculison is that in Python, memory management is handled automatically through reference counting and garbage collection.
# Reference counting keeps track of how many references point to an object, 
# and when the reference count drops to zero, the object can be deallocated from memory.
#  The garbage collector runs periodically to identify and remove objects that are no longer accessible,
#  even if their reference count is not zero. This helps prevent memory leaks and ensures efficient memory management in Python.    
