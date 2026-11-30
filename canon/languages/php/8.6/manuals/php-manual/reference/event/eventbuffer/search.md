<!-- Source: PHP Documentation, php/doc-en, reference/event/eventbuffer/search.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

EventBuffer::search

Scans the buffer for an occurrence of a string

# Description

    mixed EventBuffer::search(string $what, [int $start = -1], [int $end = -1])

Scans the buffer for an occurrence of the string `what`. It returns numeric position of the string, or `false` if the string was not found.

If the `start` argument is provided, it points to the position at which the search should begin; otherwise, the search is performed from the start of the string. If `end` argument provided, the search is performed between start and end buffer positions.

# Parameters

`what`  
String to search.

`start`  
Start search position.

`end`  
End search position.

# Return Values

Returns numeric position of the first occurrence of the string in the buffer, or `false` if string is not found.

# Examples

<div class="example">

<div class="title">

`EventBuffer::search` example

</div>

```
<?php
// Count total occurrences of 'str' in 'buf'
function count_instances($buf, $str) {
    $total = 0;
    $p     = 0;
    $i     = 0;

    while (1) {
        $p = $buf->search($str, $p);
        if ($p === FALSE) {
            break;
        }
        ++$total;
        ++$p;
    }

    return $total;
}

$buf = new EventBuffer();
$buf->add("Some string within a string inside another string");
var_dump(count_instances($buf, "str"));
?>

   
```

    int(3)

       

</div>

# See Also

EventBuffer::searchEol
