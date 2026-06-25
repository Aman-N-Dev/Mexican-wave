# Safe String Capitalizer

A lightweight Python utility demonstrating how to properly capitalize the first letter of a string without accidentally modifying identical characters that appear later in the text. 

## 📝 The Problem

When using a standard `.replace()` method in Python to capitalize the first letter, it targets *all* matching characters globally across the string. 

For example, attempting to capitalize `"aman"` using naive replacement yields `"AmAn"` instead of `"Aman"` because both instances of `"a"` are targeted. This project provides clean, edge-case-proof alternatives.

## 🚀 Solutions Implemented

This repository showcases three reliable methods to solve this problem, depending on your architectural needs:

### 1. Limited Count Replacement
Utilizes the `count` argument in Python's built-in `.replace()` method to restrict the execution to the first occurrence only.
