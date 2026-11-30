<!-- Source: PHP Documentation, php/doc-en, reference/strings/functions/sprintf.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

sprintf

Return a formatted string

# Description

    string sprintf(string $format, mixed $values)

Returns a string produced according to the formatting string `format`.

# Parameters

`values`  

# Return Values

Returns a string produced according to the formatting string `format`.

# Errors/Exceptions

# Changelog

# Examples

<div class="example">

<div class="title">

Argument swapping

</div>

The format string supports argument numbering/swapping.

```
    
<?php
$num = 5;
$location = 'tree';

$format = 'There are %d monkeys in the %s';
echo sprintf($format, $num, $location);
?>

   
```

    There are 5 monkeys in the tree

       

</div>

However imagine we are creating a format string in a separate file, commonly because we would like to internationalize it and we rewrite it as:

<div class="example">

<div class="title">

Wrong Argument Order

</div>

The format string supports argument numbering/swapping.

```
    
<?php
$num = 5;
$location = 'tree';

$format = 'The %s contains %d monkeys';
echo sprintf($format, $num, $location);
?>

   
```

</div>

We now have a problem. The order of the placeholders in the format string does not match the order of the arguments in the code. We would like to leave the code as is and simply indicate in the format string which arguments the placeholders refer to. We would write the format string like this instead:

<div class="example">

<div class="title">

Use Order Placeholder

</div>

```
    
<?php
$num = 5;
$location = 'tree';

$format = 'The %2$s contains %1$d monkeys';
echo sprintf($format, $num, $location);
?>

   
```

</div>

An added benefit is that placeholders can be repeated without adding more arguments in the code.

<div class="example">

<div class="title">

Repeated Placeholder

</div>

```
    
<?php
$num = 5;
$location = 'tree';

$format = 'The %2$s contains %1$d monkeys.
           That\'s a nice %2$s full of %1$d monkeys.';
echo sprintf($format, $num, $location);
?>

   
```

</div>

When using argument swapping, the `n$` *position specifier* must come immediately after the percent sign (`%`), before any other specifiers, as shown below.

<div class="example">

<div class="title">

Specifying padding character

</div>

```
<?php
echo sprintf("%'.9d\n", 123);
echo sprintf("%'.09d\n", 123);
?>

   
```

    ......123
    000000123

       

</div>

<div class="example">

<div class="title">

Position specifier with other specifiers

</div>

```
<?php
$num = 5;
$location = 'tree';

$format = 'The %2$s contains %1$04d monkeys';
echo sprintf($format, $num, $location);
?>

   
```

    The tree contains 0005 monkeys

       

</div>

<div class="example">

<div class="title">

`sprintf`: zero-padded integers

</div>

```
<?php
$year = 2005;
$month = 5;
$day = 6;

$isodate = sprintf("%04d-%02d-%02d", $year, $month, $day);
echo $isodate, PHP_EOL;
?>

   
```

</div>

<div class="example">

<div class="title">

`sprintf`: formatting currency

</div>

```
<?php
$money1 = 68.75;
$money2 = 54.35;
$money = $money1 + $money2;
echo $money, PHP_EOL;

$formatted = sprintf("%01.2f", $money);
echo $formatted, PHP_EOL;
?>

   
```

    123.1
    123.10

       

</div>

<div class="example">

<div class="title">

`sprintf`: scientific notation

</div>

```
<?php
$number = 362525200;

echo sprintf("%.3e", $number), PHP_EOL;
?>

   
```

    3.625e+8

       

</div>

# See Also

`printf`, `fprintf`, `vprintf`, `vsprintf`, `vfprintf`, `sscanf`, `fscanf`, `number_format`, `date`
