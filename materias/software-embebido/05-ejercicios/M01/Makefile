CFLAGS = -std=c11 -Wall -Wextra -Wconversion -Wshift-overflow=2 -O2 -g

test: test_bits
	./test_bits

test_bits: test_bits.c bits.c bits.h
	$(CC) $(CFLAGS) -o $@ test_bits.c bits.c

clean:
	rm -f test_bits
.PHONY: test clean
