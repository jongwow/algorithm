const int ALPHABET = 26;
int toNumber(char ch) { return ch - 'A'; }
struct TrieNode {
  TrieNode* children[ALPHABET];

  bool terminal;

  TrieNode() : terminal(false) { memset(children, 0, sizeof(children)); }
  ~TrieNode() {
    for (int i = 0; i < ALPHABET; i++) {
      if (children[i]) {
        delete children[i];
      }
    }
  }

  void insert(const char* key) {
    if (*key == 0) {
      terminal = true;
      return;
    }
    int next = toNumber(*key);

    if (children[next] == NULL) {
      children[next] = new TrieNode();
    }
    children[next]->insert(key + 1);
  }

  TrieNode* find(const char* key) {
    if (*key == 0) {
      return this;
    }
    int next = toNumber(*key);
    if (children[next] == NULL) return NULL;
    return children[next]->find(key + 1);
  }
};
