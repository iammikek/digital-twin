<!-- Source: PHP Documentation, php/doc-en, reference/curl/curlstringfile/construct.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

CURLStringFile::\_\_construct

Create a CURLStringFile object

# Description

<div data-wrapper="1" role="CURLStringFile">

public

</div>

<div data-wrapper="1" role="CURLStringFile">

CURLStringFile::\_\_construct

</div>

<div data-wrapper="1" role="CURLStringFile">

string

</div>

<div data-wrapper="1" role="CURLStringFile">

data

</div>

<div data-wrapper="1" role="CURLStringFile">

string

</div>

<div data-wrapper="1" role="CURLStringFile">

postname

</div>

<div data-wrapper="1" role="CURLStringFile">

string

</div>

<div data-wrapper="1" role="CURLStringFile">

mime

</div>

<div data-wrapper="1" role="CURLStringFile">

"application/octet-stream"

</div>

Creates a `CURLStringFile` object, used to upload a file with `CURLOPT_POSTFIELDS`.

# Parameters

`data`  
The contents to be uploaded.

`postname`  
The name of the file to be used in the upload data.

`mime`  
MIME type of the file (default is `application/octet-stream`).

# Examples

<div class="example">

<div class="title">

`CURLStringFile::__construct` example

</div>

```
<?php
/* http://example.com/upload.php:
<?php
var_dump($_FILES);
var_dump(file_get_contents($_FILES['test_string']['tmp_name']));
?>
*/

// Create a cURL handle
$ch = curl_init('http://example.com/upload.php');

// Create a CURLStringFile object
$cstringfile = new CURLStringFile('test upload contents','test.txt','text/plain');

// Assign POST data
$data = array('test_string' => $cstringfile);
curl_setopt($ch, CURLOPT_POST, 1);
curl_setopt($ch, CURLOPT_POSTFIELDS, $data);

// Execute the handle
curl_exec($ch);
?>

   
```

    array(1) {
      ["test_string"]=>
      array(5) {
        ["name"]=>
        string(8) "test.txt"
        ["type"]=>
        string(10) "text/plain"
        ["tmp_name"]=>
        string(14) "/tmp/phpTtaoCz"
        ["error"]=>
        int(0)
        ["size"]=>
        int(20)
      }
    }
    string(20) "test upload contents"

       

</div>

# See Also

`curl_setopt`
