import argparse
import numpy as np
import matplotlib.pyplot as plt

# linear_algebra_examples.py
# This scripts runs python code blocks from
# "Linear Algebra: Theory, Intuition, Code" by Mike Cohen

def greet():
    print(f"Cohen book Linear Algebra")
    
def run_all():
    print("Running all code blocks...")
    code_block_2_3()
    transpose1()

def code_block_2_3():
    print("running code bock 2.3")
    v = np.array([2, -1])
    plt.plot([0, v[0]], [0, v[1]])
    plt.axis([-3,3,-3,3])
    
def transpose1():
    print("running transpose1")
    A = np.array([[1, 2, 3], [4, 5, 6]])
    print(A)
    print(A.shape)
    print(A.T)
    print(A.T.shape)

def main():
    # Call greet
    greet()

    parser = argparse.ArgumentParser(description="Example script") 
    parser.add_argument("run_what", help="select all or specific block")
    # parser.add_argument("--age", type=int, help="Your age", default=0)

    args = parser.parse_args()

    print(f"the script will run {args.run_what} code block(s)")
    
    if args.run_what == "all":
        run_all()

# Entry point
if __name__ == "__main__":
    main()
