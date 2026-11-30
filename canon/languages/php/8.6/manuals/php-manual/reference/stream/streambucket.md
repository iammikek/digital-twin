<!-- Source: PHP Documentation, php/doc-en, reference/stream/streambucket.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

A stream bucket is a chunk of a stream which can be extracted from bucket brigades.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

StreamBucket

</div>

<div role="class" data-wrapper="1" role="comment">

Properties

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

resource

</div>

<div data-wrapper="1" role="class">

bucket

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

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

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

datalen

</div>

<div data-wrapper="1" role="class">

public

</div>

<div data-wrapper="1" role="class">

readonly

</div>

<div data-wrapper="1" role="class">

int

</div>

<div data-wrapper="1" role="class">

dataLength

</div>

# Properties

<div data-wrapper="1" role="class">

resource `bucket`  
A `userfilter.bucket` resource.

string `data`  
The current string in the bucket.

int `datalen`  
The length of the string in the bucket. Deprecated as of PHP 8.4 in favor of `StreamBucket::$dataLength`.

int `dataLength`  
The length of the string in the bucket.

</div>

# See Also

<div data-wrapper="1" role="class">

stream_bucket_new

</div>

<div data-wrapper="1" role="class">

stream_bucket_append

</div>

<div data-wrapper="1" role="class">

stream_bucket_prepend

</div>

<div data-wrapper="1" role="class">

stream_bucket_make_writeable

</div>
