CC ?= cc
CFLAGS ?= -std=c11 -O2 -Wall -Wextra -Werror
all: test_native
test_native: ali_continuity.c test_native.c
	$(CC) $(CFLAGS) -o $@ $^
test: test_native
	./test_native
clean:
	rm -f test_native
