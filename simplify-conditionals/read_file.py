# by Kami Bigdely
# Remove control flag
# Reference: https://stackoverflow.com/a/10140333/81306
# This code snippet reads up to the end of the file

def read_file(file_path, chunk_size=16):
    with open(file_path, "rb") as file:
        while True:
            chunk = file.read(chunk_size)

            if chunk == b"":
                break

            print(chunk)
            # Process the chunk here.


if __name__ == "__main__":
    read_file("foobar.file")
