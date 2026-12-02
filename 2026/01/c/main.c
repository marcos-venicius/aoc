
#include <string.h>
#include <stdio.h>
#include <stdlib.h>

#define COUNTER_SIZE 1000

static int counter[COUNTER_SIZE] = {0};

size_t read_entire_file(const char *filename, char **data) {
  FILE *fp = fopen(filename, "rb");

  if (fp == NULL) {
    perror("fopen");
    exit(1);
  }

  fseek(fp, 0, SEEK_END);
  long file_size = ftell(fp);
  rewind(fp);

  char *buffer = (char*)malloc(file_size + 1);

  if (buffer == NULL) {
    perror("malloc");
    fclose(fp);
    exit(1);
  }

  size_t bytes_read = fread(buffer, 1, file_size, fp);

  buffer[bytes_read] = '\0';

  *data = buffer;

  return file_size;
}

int parse_data(const char *data, size_t data_size, int **out) {
  size_t size = 0;

  for (size_t i = 0; data[i] != '\0'; i++) {
    if (data[i] == '\n') size++;
  }

  int *list = malloc(sizeof(int) * size);

  size_t cursor = 0;
  size_t bot = 0;
  int index = 0;

  while (cursor < data_size) {
    bot = cursor;
    while (data[cursor] >= '0' && data[cursor] <= '9') cursor++;

    int num_size = cursor - bot + 1;

    char n_str[num_size];

    memcpy(n_str, data + bot, num_size);

    n_str[num_size - 1] = '\0';

    int number = atoi(n_str);

    cursor++; // skip '\n'

    list[index++] = number;
  }

  if (out != NULL)
    *out = list;

  return size;
}

#define TEST 0

int most_common(int not1, int not2) {
  int g = 0;

  for (size_t i = 0; i < COUNTER_SIZE; i++) {
    if (counter[i] == 0) continue;
    if (counter[i] <= counter[g]) continue;

    if ((not1 != -1 && i == not1) || (not2 != -1 && i == not2))
      continue;

    g = i;
  }

  return g;
}

int least_common(int not1, int not2) {
  int g = -1;

  for (size_t i = 0; i < COUNTER_SIZE; i++) {
    if (counter[i] == 0) continue;

    if (g == -1) {
      g = i;
      continue;
    }

    if (counter[i] > counter[g]) continue;

    if ((not1 != -1 && i == not1) || (not2 != -1 && i == not2))
      continue;

    g = i;
  }

  return g;
}

int main() {

  char *data;
  size_t data_size;
  #if TEST
  data_size = read_entire_file("./test.txt", &data);
  #else
  data_size = read_entire_file("./input.txt", &data);
  #endif

  int *numbers;

  size_t numbers_size = parse_data(data, data_size, &numbers);

  for (size_t i = 0; i < numbers_size; i++) counter[numbers[i]]++;

  int a = most_common(-1, -1);
  int b = most_common(a, -1);
  int c = most_common(a, b);

  int x = least_common(-1, -1);
  int y = least_common(x, -1);
  int z = least_common(x, y);

  printf("P1: %d\n", a * b * c);
  printf("P2: %d\n", x * y * z);

  return 0;
}
