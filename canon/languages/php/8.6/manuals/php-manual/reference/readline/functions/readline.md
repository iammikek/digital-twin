<!-- Source: PHP Documentation, php/doc-en, reference/readline/functions/readline.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

readline

Reads a line

# Description

    string readline([string $prompt = null])

Reads a single line from the user. You must add this line to the history yourself using `readline_add_history`.

# Parameters

`prompt`  
You may specify a string with which to prompt the user.

# Return Values

Returns a single string from the user. The line returned has the ending newline removed. If there is no more data to read, then `false` is returned.

# Examples

<div class="example">

<div class="title">

`readline` Example

</div>

```
<?php
//get 3 commands from user
for ($i=0; $i < 3; $i++) {
        $line = readline("Command: ");
        readline_add_history($line);
}

//dump history
print_r(readline_list_history());

//dump variables
print_r(readline_info());
?>

   
```

</div>
