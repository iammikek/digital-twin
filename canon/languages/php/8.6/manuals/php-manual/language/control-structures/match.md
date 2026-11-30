<!-- Source: PHP Documentation, php/doc-en, language/control-structures/match.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# match

The `match` expression branches evaluation based on an identity check of a value. Similarly to a `switch` statement, a `match` expression has a subject expression that is compared against multiple alternatives. Unlike `switch`, it will evaluate to a value much like ternary expressions. Unlike `switch`, the comparison is an identity check (`===`) rather than a weak equality check (`==`). Match expressions are available as of PHP 8.0.0.

<div class="example">

<div class="title">

Structure of a `match` expression

</div>

```
<?php
$return_value = match (subject_expression) {
    single_conditional_expression => return_expression,
    conditional_expression1, conditional_expression2 => return_expression,
};

  
```

<div class="example">

<div class="title">

Basic `match` usage

</div>

```
<?php
$food = 'cake';

$return_value = match ($food) {
    'apple' => 'This food is an apple',
    'bar' => 'This food is a bar',
    'cake' => 'This food is a cake',
};

var_dump($return_value);

  
```

    string(19) "This food is a cake"

       

</div>

<div class="example">

<div class="title">

Example of using `match` with comparison operators

</div>

```
<?php
$age = 18;

$output = match (true) {
    $age < 2 => "Baby",
    $age < 13 => "Child",
    $age <= 19 => "Teenager",
    $age >= 40 => "Adult",
    $age > 19 => "Young adult",
};

var_dump($output);

  
```

    string(8) "Teenager"

       

</div>

> [!NOTE]
> The result of a `match` expression does not need to be used.

> [!NOTE]
> When a `match` expression is used as a standalone expression, it *must* be terminated by a semicolon `;`.

</div>

The `match` expression is similar to a `switch` statement but has some key differences:

- A `match` arm compares values strictly (`===`) instead of loosely as the switch statement does.

- A `match` expression returns a value.

- `match` arms do not fall through to later cases the way `switch` statements do.

- A `match` expression must be exhaustive.

Like `switch` statements, `match` expressions are executed match arm by match arm. In the beginning, no code is executed. The conditional expressions are only evaluated if all previous conditional expressions failed to match the subject expression. Only the return expression corresponding to the matching conditional expression will be evaluated. For example:

<div class="informalexample">

```
<?php
$result = match ($x) {
    foo() => 'value',
    $this->bar() => 'value', // $this->bar() isn't called if foo() === $x
    $this->baz => beep(), // beep() isn't called unless $x === $this->baz
    // etc.
};

   
```

</div>

`match` expression arms may contain multiple expressions separated by a comma. That is a logical OR, and is a shorthand for multiple match arms with the same right-hand side.

<div class="informalexample">

```
<?php
$result = match ($x) {
    // This match arm:
    $a, $b, $c => 5,
    // Is equivalent to these three match arms:
    $a => 5,
    $b => 5,
    $c => 5,
};

   
```

</div>

A special case is the `default` pattern. This pattern matches anything that wasn't previously matched. For example:

<div class="informalexample">

```
<?php
$expressionResult = match ($condition) {
    1, 2 => foo(),
    3, 4 => bar(),
    default => baz(),
};

   
```

</div>

> [!NOTE]
> Multiple default patterns will raise an `E_FATAL_ERROR` error.

A `match` expression must be exhaustive. If the subject expression is not handled by any match arm, an `UnhandledMatchError` is thrown.

<div class="example">

<div class="title">

Example of an unhandled match expression

</div>

```
<?php
$condition = 5;

try {
    match ($condition) {
        1, 2 => foo(),
        3, 4 => bar(),
    };
} catch (UnhandledMatchError $e) {
    var_dump($e);
}

  
```

    object(UnhandledMatchError)#1 (7) {
      ["message":protected]=>
      string(22) "Unhandled match case 5"
      ["string":"Error":private]=>
      string(0) ""
      ["code":protected]=>
      int(0)
      ["file":protected]=>
      string(6) "script"
      ["line":protected]=>
      int(5)
      ["trace":"Error":private]=>
      array(0) {
      }
      ["previous":"Error":private]=>
      NULL
    }

      

</div>

## Using match expressions to handle non-identity checks

It is possible to use a `match` expression to handle non-identity conditional cases by using `true` as the subject expression.

<div class="example">

<div class="title">

Using a generalized match expression to branch on integer ranges

</div>

```
<?php
$age = 23;

$result = match (true) {
    $age >= 65 => 'senior',
    $age >= 25 => 'adult',
    $age >= 18 => 'young adult',
    default => 'kid',
};

var_dump($result);

   
```

    string(11) "young adult"

       

</div>

<div class="example">

<div class="title">

Using a generalized match expression to branch on string content

</div>

```
<?php

$text = 'Bienvenue chez nous';

$result = match (true) {
    str_contains($text, 'Welcome'), str_contains($text, 'Hello') => 'en',
    str_contains($text, 'Bienvenue'), str_contains($text, 'Bonjour') => 'fr',
    // ...
};

var_dump($result);

   
```

    string(2) "fr"

       

</div>
