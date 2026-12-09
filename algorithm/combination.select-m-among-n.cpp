#include <iostream>
#include <vector>
using namespace std;

void printPicked(vector<int>& picked) { return; }

void pick(int n, vector<int>& picked, int toPick) {
  // base case
  if (toPick == 0) {
    printPicked(picked);
  }
  int smallest = picked.empty() ? 0 : picked.back() + 1;

  for (int next = smallest; next < n; next++) {
    picked.push_back(next);
    pick(n, picked, toPick - 1);
    picked.pop_back();
  }
}
int main() { cout << "hello world" << endl; }