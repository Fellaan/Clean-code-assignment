# The dice example

## What it does
The program rolls five dice and sum up the total of the die rolls. The code is in [`src/dice/dice.py`](src\dice\dice.py).

- `Die`: Represents a single die. `__init__` creates the object and decides how many sides each die has, checks if its a valid die and has atleast 2 sides. Also how the dice should roll with the import `random` and sets current value to None.
 `roll()` throws the die and returns the value of the roll.
        
- `Hand`: represents the five dice that are rolled together. `__init__` creates the hand, this decides how many dice each hand should have and also how they are rolled. In this case with the `random.Random` import.
`roll(self)` calls for all dice to roll and save the rolls in a list.
`total(self)` takes the list of the rolls and sum all of them together.

## The code
```python
    def __init__(self, sides: int = 6, rng: random.Random | None = None) -> None:
        if sides < 2:
            raise ValueError(f"a die needs at least 2 sides, got {sides}")
        self.sides = sides
        self._rng = rng or random.Random()
        self.value: int | None = None
``` 
The constructor's `rng` parameter exists so the class can be tested with a seeded
`random.Random`: the same seed produces the same sequence of rolls every run. If no
`rng` is injected, the die creates its own `random.Random()` inside `__init__`, so
each die gets an independent stream by default. The default is `None` rather than
`random.Random()` because default arguments are evaluated once at definition time,
which would make every die share one generator and couple their rolls. Injecting
the same instance into several dice would couple them in the same way, but that is
then an explicit choice by the caller.
This is by design to make the code easier to test as we when testing know the output, we can inject a `random.Random` that is seeded thus getting the exact same output each time.

## Measurements
|method |cyclomatic complexity | cognitive complexity| 
| :---- | :--------------------: | ------------------: |
|M 9:4 Die.__init__    |3      | 0                |
|M 25:4 Hand.__init__  |3      | 0|
|M 33:4 Hand.total| 3| 1|
|M 29:4 Hand.roll| 2| 1|
|M 16:4 Die.roll| 1| 2|

To get the measurements the command to be run is: `uv run poe metrics`. 
The cyclomatic complexity counts the amount of independent paths through a method lower number is generally better.<br>
The cognitive complexity measures how hard the code is to read for a human. Here lower a score is also better.

## Test coverage

![A picture of the coverage of dice.py](img/coverage.png)
*Figure 1. The coverage report for `dice.py`. Every line is green: the tests run all of it, the error for a die
with too few sides too.*

## Diagrams
```mermaid
classDiagram
  Hand *-- Die
  class Die {
    +int sides
    +rng random
    +int value
    +roll() int
  }
  class Hand {
    +count int
    +list dice
    +rng random
    +roll() list
    +total() int
  }
```

```mermaid
flowchart TD
    A([uv run python -m dice]) --> B["main()"]
    B --> C["Hand(count=5)"]
    C --> D{rng given?}
    D -- no --> E["Create random.Random()"]
    D -- yes --> F["Use given rng"]
    E --> G["Create 5 Die objects<br/>all sharing the same rng"]
    F --> G
    G --> H{"sides >= 2?"}
    H -- no --> X([ValueError])
    H -- yes --> I["Die ready<br/>value = None"]
    I --> J["hand.roll()"]
    J --> K["die.roll():<br/>rng.randint(1, sides)"]
    K --> L["Store result in die.value"]
    L --> M{More dice?}
    M -- yes --> K
    M -- no --> N["Return list of values"]
    N --> O["hand.total()"]
    O --> P["Sum of die.value<br/>(None counts as 0)"]
    P --> Q["Print: You rolled: 3 5 1 6 2 = 17"]
    Q --> R([End])
```