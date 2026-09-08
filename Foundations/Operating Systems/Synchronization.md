---
type: concept
domain: foundations
status: draft
---

# Synchronization
Making sure multiple threads or processes coordinate safely when they share data or resources
- **Shared State**: Data or resource reachable by more than one concurrent execution stream. Mutable when an operation can change it
- **Invariant**: Property that must be true whenever other threads are allowed to observe the shared object
- **Race Condition**: Outcome depends on an uncontrolled interleaving accesses to shared state, including at least one write
- **Critical Section/Region**: Code that accesses shared state whose correctness requires excluding conflicting concurrent modification

## Correctness
Critical section solution requires
1. Mutual exclusion: at most one participant is in a protected critical section at a time
2. Progress: If section is free and some participants want to enter, participant doing unrelated non-critical work must not prevent a choice
3. Bounded waiting / No starvation: After participant requests entry, there is a bound on how often others can overtake it, it cannot wait forever
4. Realistic Generality: Correctness must not depend on lucky relative CPU speeds, an exact instruction timing, or only one execution configuration

## Test-and-Set
Atomic operation that checks a lock's current value and sets it to locked in one indivisible step
- **Atomic**: an operation that happens as one indivisible step - no other thread can observe or interfere halfway through it
```
lock = false   // free

Thread A: test_and_set(lock) → returns false, sets lock = true
Thread B: test_and_set(lock) → returns true

bool test_and_set(bool *p) {
    /* This entire read-and-write is one hardware-atomic operation. */
    bool old = *p;
    *p = true;
    return old;
}
```

### Spinlock
A lock where a thread repeatedly checks (spins) until lock becomes available
- Successful handoff can avoid putting waiter to sleep and later scheduling it again

```
void lock(bool *held) {
    for (;;) {                 // keep trying forever
        while (*held) {        // if lock is busy...
            /* just wait efficiently */
        }

        if (!test_and_set(held)) {
            return;            // successfully got the lock
        }
    }
}
```

**Costs**
- Waiting CPU executes no useful application work
- Contention creates repeated shared-memory/coherence traffic
- basic test-and-set lock need not provide bounded waiting

### Blocking Mutex
Places unsuccessful acquirer on waiter queue and makes it blocked, releasing makes waiter ready
- Thread that fails to get lock goes to sleep instead of repeated checking
- CPU can run other work rather than executing a polling loop
```
Thread A holds the lock.

Thread B tries to lock:
→ lock is busy
→ B is placed on a waiting queue
→ B becomes Blocked

Thread A unlocks:
→ B is woken up
→ B becomes Ready
→ scheduler can run B later
```

**Costs**
- Blocking/Waking requires more OS work
- Lost wakeup: thread decides to sleep just after the event it was waiting for, has already happened / Thread can sleep forever even though lock is free
	- Internal atomic mechanism used to check state

### Semaphore
Counter of available permits / Combines integer permit count with waiter queue
- Default of 1 semaphore / guard one-at-a-time entry like mutex
- N semaphore can represent N available units

```
wait() = try to take one permit
	count > 0: take one and continue
	count = 0: block and wait

signal() = add/give one permit
	someone is waiting: wake one waiter
	otherwise: increase stored count

Semaphore count = 2

Thread A: wait() → count becomes 1
Thread B: wait() → count becomes 0
Thread C: wait() → no permits → Blocked

Thread A: signal() → wakes C
```

**Bounder Buffer / Three Semaphores**
Bounder buffer of capacity N requires
```
mutex = 1   → only one thread may modify the buffer structure at once
empty = N   → how many empty spaces are available
full  = 0   → how many items are available

producer() {
    while (true) {
        item = produce();       /* no buffer lock needed */
        wait(empty);            /* reserve one empty slot */
        wait(mutex);
        insert_item(item);
        signal(mutex);
        signal(full);           /* publish one complete item */
    }
}

consumer() {
    while (true) {
        wait(full);             /* reserve one existing item */
        wait(mutex);
        item = remove_item();
        signal(mutex);
        signal(empty);          /* publish one newly empty slot */
        consume(item);          /* no buffer lock needed */
    }
}
```
Wait until resource exists (empty/full) then lock the buffer to modify it

### Monitor / Condition Variable
**Monitor**
Shared data + functions that access that data + automatic mutual-exclusion lock
- Only a single thread is active in the monitor at a time

```
monitor BoundedBuffer
  shared data: buffer, count
  procedures: put(), get()
```

**Condition Variable**
Lets a thread sleep while waiting for that state to change
- Consumer does cv_wait(not_empty): release monitor lock + goes to sleep
- `while` instead of `if` to recheck the condition safely before another thread take the item
![[Synchronization-img-20260818-004119.png]]