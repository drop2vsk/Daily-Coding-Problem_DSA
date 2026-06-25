"""
Problem:
    Find iPhone Variants in a Concatenated String
Given a string containing concatenated Apple product names and model identifiers, extract all iPhone variants present in the string.
Input:
    A string s consisting of product names concatenated together.
Example
Input:
    Iphone11macbookipodiphone12macairiphone14
Output:
    iphone11
    iphone12
    iphone14
"""

import re


class Solution:
    def find_Iphone(self, string):
        self.string = string
        # iphone_variant = re.findall(r"iphone[0-9][0-9]", string)  # only able to find the double digit value so it may ignore the iphone8
        iphone_variant = re.findall(r"iphone\d+", string)
        return iphone_variant


problem = Solution()
print(problem.find_Iphone("iphone11macbookipodiphone12macairiphone14iwatchIphone8"))
