<!-- Source: PHP Documentation, php/doc-en, reference/ibase/functions/ibase-name-result.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

ibase_name_result

Assigns a name to a result set

# Description

    bool ibase_name_result(resource $result, string $name)

This function assigns a name to a result set. This name can be used later in UPDATE\|DELETE ... WHERE CURRENT OF `name` statements.

# Parameters

`result`  
An InterBase result set.

`name`  
The name to be assigned.

# Return Values

# Examples

<div class="example">

<div class="title">

`ibase_name_result` example

</div>

```
<?php
$result = ibase_query("SELECT field1,field2 FROM table FOR UPDATE");
ibase_name_result($result, "my_cursor");

$updateqry = ibase_prepare("UPDATE table SET field2 = ? WHERE CURRENT OF my_cursor");

for ($i = 0; ibase_fetch_row($result); ++$i) {
    ibase_execute($updateqry, $i);
}
?>

   
```

</div>

# See Also

ibase_prepare

ibase_execute
