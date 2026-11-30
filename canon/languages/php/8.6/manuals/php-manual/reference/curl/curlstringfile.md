<!-- Source: PHP Documentation, php/doc-en, reference/curl/curlstringfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

`CURLStringFile` makes it possible to upload a file directly from a variable. This is similar to `CURLFile`, but works with the contents of the file, not filename. This class or `CURLFile` should be used to upload the contents of the file with `CURLOPT_POSTFIELDS`.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

CURLStringFile

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

data

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

postname

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

string

</div>

<div data-wrapper="1" role="class">

mime

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`data`  
The contents to be uploaded.

`postname`  
The name of the file to be used in the upload data.

`mime`  
MIME type of the file (default is `application/octet-stream`).

</div>

# See Also

<div data-wrapper="1" role="class">

`curl_setopt`, `CURLFile`

</div>
