<!-- Source: PHP Documentation, php/doc-en, reference/fileinfo/functions/finfo-open.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

finfo_open

finfo::\_\_construct

Create a new finfo instance

# Description

    finfo finfo_open([int $flags = FILEINFO_NONE], [string $magic_database = null])

(constructor):

<div data-wrapper="1" role="finfo">

public

</div>

<div data-wrapper="1" role="finfo">

finfo::\_\_construct

</div>

<div data-wrapper="1" role="finfo">

int

</div>

<div data-wrapper="1" role="finfo">

flags

</div>

<div data-wrapper="1" role="finfo">

FILEINFO_NONE

</div>

<div data-wrapper="1" role="finfo">

string

</div>

<div data-wrapper="1" role="finfo">

null

</div>

<div data-wrapper="1" role="finfo">

magic_database

</div>

<div data-wrapper="1" role="finfo">

null

</div>

This function opens a magic database and returns its instance.

# Parameters

`flags`  
One or disjunction of more [Fileinfo constants](#fileinfo.constants).

`magic_database`  
Name of a magic database file, usually something like `/path/to/magic.mime`. If not specified, the `MAGIC` environment variable is used. If the environment variable isn't set, then PHP's bundled magic database will be used.

Passing `null` or an empty string will be equivalent to the default value.

# Return Values

(Procedural style only) Returns an `finfo` instance on success,.

# Changelog

| Version | Description |
|----|----|
| 8.1.0 | Returns an `finfo` instance now; previously, a `resource` was returned. |
| 8.0.3 | `magic_database` is nullable now. |

# Examples

<div class="example">

<div class="title">

</div>

```
<?php
$finfo = new finfo(FILEINFO_MIME, "/usr/share/misc/magic"); // return mime type ala mimetype extension

/* get mime-type for a specific file */
$filename = "/usr/local/something.txt";
echo $finfo->file($filename);

?>

  
```

</div>

<div class="example">

<div class="title">

</div>

```
<?php
$finfo = finfo_open(FILEINFO_MIME, "/usr/share/misc/magic"); // return mime type ala mimetype extension

if (!$finfo) {
    echo "Opening fileinfo database failed";
    exit();
}

/* get mime-type for a specific file */
$filename = "/usr/local/something.txt";
echo finfo_file($finfo, $filename);

/* close connection */
finfo_close($finfo);
?>

   
```

</div>

    text/plain; charset=us-ascii

      

# Notes

> [!NOTE]
> Generally, using the bundled magic database (by leaving `magic_database` and the `MAGIC` environment variables unset) is the best course of action unless you specifically need a custom magic database.

# See Also

finfo_close
