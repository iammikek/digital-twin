<!-- Source: PHP Documentation, php/doc-en, reference/apache/functions/apache-note.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

apache_note

Get and set apache request notes

# Description

    string apache_note(string $note_name, [string $note_value = null])

This function is a wrapper for Apache's `table_get` and `table_set`. It edits the table of notes that exists during a request. The table's purpose is to allow Apache modules to communicate.

The main use for `apache_note` is to pass information from one module to another within the same request.

# Parameters

`note_name`  
The name of the note.

`note_value`  
The value of the note.

# Return Values

If `note_value` is omitted or `null`, it returns the current value of note `note_name`. Otherwise, it sets the value of note `note_name` to `note_value` and returns the previous value of note `note_name`. If the note cannot be retrieved, `false` is returned.

# Changelog

| Version | Description                   |
|---------|-------------------------------|
| 8.0.0   | `note_value` is nullable now. |

# Examples

<div class="example">

<div class="title">

Passing information between PHP and Perl

</div>

```
<?php

apache_note('name', 'Fredrik Ekengren');

// Call perl script
virtual("/perl/some_script.pl");

$result = apache_note("resultdata");
?>

    
```

```
# Get Apache request object
my $r = Apache->request()->main();

# Get passed data
my $name = $r->notes('name');

# some processing

# Pass result back to PHP
$r->notes('resultdata', $result);

    
```

</div>

<div class="example">

<div class="title">

Logging values in access.log

</div>

```
<?php

apache_note('sessionID', session_id());

?>

    
```

```
# "%{sessionID}n" can be used in the LogFormat directive

    
```

</div>

# See Also

`virtual`
