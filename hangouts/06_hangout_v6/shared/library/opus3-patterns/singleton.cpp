// Singleton Pattern - Ensures a class only has one instance and provides a global point of access to it.

#include <iostream>
using namespace std;

class Singleton {
private:
    static Singleton* instance;

    // Private constructor so that no objects can be created.
    Singleton() {}

public:
    static Singleton* getInstance() {
        if (!instance)
            instance = new Singleton;
        return instance;
    }

    void someBusinessLogic() {
        // ...
    }
};

Singleton* Singleton::instance = 0;

int main() {
    Singleton* s = Singleton::getInstance();
    s->someBusinessLogic();
    return 0;
}

// Singleton is a creational design pattern that lets you ensure that a class has only one instance, while providing a global access point to this instance.
// It's useful for coordinating actions across a system, like managing a shared resource or providing a global access point to some service.
// However, singletons can make unit testing more difficult and they're often overused. Consider alternatives like dependency injection.