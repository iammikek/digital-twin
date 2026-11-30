<!-- Source: PHP Documentation, php/doc-en, reference/curl/curlfile.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

This class or `CURLStringFile` should be used to upload a file with `CURLOPT_POSTFIELDS`.

</div>

<div data-wrapper="1" role="class">

Unserialization of `CURLFile` instances is not allowed. As of PHP 7.4.0, serialization is forbidden in the first place.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

CURLFile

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

name

</div>

<div data-wrapper="1" role="class">

""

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

<div data-wrapper="1" role="class">

""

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

""

</div>

<div role="class" data-wrapper="1" role="comment">

Methods

</div>

# Properties

<div data-wrapper="1" role="class">

`name`  
Name of the file to be uploaded.

`mime`  
MIME type of the file (default is `application/octet-stream`).

`postname`  
The name of the file in the upload data (defaults to the `name` property).

</div>

# See Also

<div data-wrapper="1" role="class">

`curl_setopt`, `CURLStringFile`

</div>
