<!-- Source: PHP Documentation, php/doc-en, reference/spl/multipleiterator/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

MultipleIterator::\_\_construct

Constructs a new MultipleIterator

# Description

<div data-wrapper="1" role="MultipleIterator">

public

</div>

<div data-wrapper="1" role="MultipleIterator">

MultipleIterator::\_\_construct

</div>

<div data-wrapper="1" role="MultipleIterator">

int

</div>

<div data-wrapper="1" role="MultipleIterator">

flags

</div>

<div data-wrapper="1" role="MultipleIterator">

MultipleIterator::MIT_NEED_ALL \| MultipleIterator::MIT_KEYS_NUMERIC

</div>

Construct a new MultipleIterator.

# Parameters

`flags`  
The flags to set, according to the [Flag Constants](#multipleiterator.constants). `MultipleIterator::MIT_NEED_ALL` or `MultipleIterator::MIT_NEED_ANY`, `MultipleIterator::MIT_KEYS_NUMERIC` or `MultipleIterator::MIT_KEYS_ASSOC`

Defaults to `MultipleIterator::MIT_NEED_ALL`\|`MultipleIterator::MIT_KEYS_NUMERIC`.

# Examples

<div id="multipleiterator.example.basic" class="example">

<div class="title">

Iterating a MultipleIterator

</div>

```
<?php
$people = new ArrayIterator(array('John', 'Jane', 'Jack', 'Judy'));
$roles  = new ArrayIterator(array('Developer', 'Scrum Master', 'Project Owner'));

$team = new MultipleIterator($flags);
$team->attachIterator($people, 'person');
$team->attachIterator($roles, 'role');

foreach ($team as $member) {
    print_r($member);
}
?>

    
```

Output with `$flags = MIT_NEED_ALL|MIT_KEYS_NUMERIC`

    Array
    (
        [0] => John
        [1] => Developer
    )
    Array
    (
        [0] => Jane
        [1] => Scrum Master
    )
    Array
    (
        [0] => Jack
        [1] => Project Owner
    )
        

Output with `$flags = MIT_NEED_ANY|MIT_KEYS_NUMERIC`

    Array
    (
        [0] => John
        [1] => Developer
    )
    Array
    (
        [0] => Jane
        [1] => Scrum Master
    )
    Array
    (
        [0] => Jack
        [1] => Project Owner
    )
    Array
    (
        [0] => Judy
        [1] =>
    )
        

Output with `$flags = MIT_NEED_ALL|MIT_KEYS_ASSOC`

    Array
    (
        [person] => John
        [role] => Developer
    )
    Array
    (
        [person] => Jane
        [role] => Scrum Master
    )
    Array
    (
        [person] => Jack
        [role] => Project Owner
    )
        

Output with `$flags = MIT_NEED_ANY|MIT_KEYS_ASSOC`

    Array
    (
        [person] => John
        [role] => Developer
    )
    Array
    (
        [person] => Jane
        [role] => Scrum Master
    )
    Array
    (
        [person] => Jack
        [role] => Project Owner
    )
    Array
    (
        [person] => Judy
        [role] =>
    )
        

</div>

# See Also

[Flag Constants](#multipleiterator.constants), MultipleIterator::valid
