#include "../lib/template.cpp"

string cock(string command) {
  return command.replace("34", "45");
}

int main() {
  cout << cock("12345") << endl;
}
