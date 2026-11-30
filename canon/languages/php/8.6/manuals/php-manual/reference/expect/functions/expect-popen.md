<!-- Source: PHP Documentation, php/doc-en, reference/expect/functions/expect-popen.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

expect_popen

Execute command via Bourne shell, and open the PTY stream to the process

# Description

    resource expect_popen(string $command)

Execute command via Bourne shell, and open the PTY stream to the process.

# Parameters

`command`  
Command to execute.

# Return Values

Returns an open PTY stream to the processes `stdio`, `stdout`, and `stderr`.

On failure this function returns `false`.

# Examples

<div class="example">

<div class="title">

`expect_popen` example

</div>

```
<?php
// Login to the PHP.net CVS repository:
$stream = expect_popen ("cvs -d :pserver:anonymous@cvs.php.net:/repository login");
sleep (3);
fwrite ($stream, "phpfi\n");
fclose ($stream);
?>

   
```

</div>

# See Also

popen
