<!-- Source: PHP Documentation, php/doc-en, reference/mysql_xdevapi/mysql_xdevapi/sqlstatementresult/getwarnings.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

SqlStatementResult::getWarnings

Get warnings from last operation

# Description

    array mysql_xdevapi\SqlStatementResult::getWarnings()

# Parameters

# Return Values

An array of Warning objects from the last operation. Each object defines an error 'message', error 'level', and error 'code'. An empty array is returned if no errors are present.

# Examples

<div class="example">

<div class="title">

`mysql_xdevapi\SqlStatementResult::getWarnings` example

</div>

```
<?php

/* ... */

?>

   
```

</div>
