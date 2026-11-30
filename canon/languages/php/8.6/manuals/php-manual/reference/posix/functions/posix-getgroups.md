<!-- Source: PHP Documentation, php/doc-en, reference/posix/functions/posix-getgroups.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

posix_getgroups

Return the group set of the current process

# Description

    array posix_getgroups()

Gets the group set of the current process.

# Parameters

# Return Values

Returns an array of integers containing the numeric group ids of the group set of the current process, .

# Examples

<div class="example">

<div class="title">

Example use of `posix_getgroups`

</div>

```
<?php

$groups = posix_getgroups();

print_r($groups);
?>

    
```

    Array
    (
        [0] => 4
        [1] => 20
        [2] => 24
        [3] => 25
        [4] => 29
        [5] => 30
        [6] => 33
        [7] => 44
        [8] => 46
        [9] => 104
        [10] => 109
        [11] => 110
        [12] => 1000
    )

        

</div>

# See Also

`posix_getgrgid`
