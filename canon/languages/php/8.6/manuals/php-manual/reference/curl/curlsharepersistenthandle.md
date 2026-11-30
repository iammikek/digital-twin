<!-- Source: PHP Documentation, php/doc-en, reference/curl/curlsharepersistenthandle.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Introduction

<div data-wrapper="1" role="class">

Represents a persistent cURL "share" handle, created by `curl_share_init_persistent`. Unlike `CurlShareHandle` (created with `curl_share_init`), this handle persists across requests. Use `curl_share_setopt` to configure what data is shared.

</div>

# Class synopsis

<div data-wrapper="1" role="class">

final

</div>

<div data-wrapper="1" role="class">

CurlSharePersistentHandle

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

array

</div>

<div data-wrapper="1" role="class">

options

</div>

# Properties

<div data-wrapper="1" role="class">

`options`  
The `CURL_LOCK_DATA_*` caches shared between requests using this handle.

</div>

# Changelog

| Version | Description          |
|---------|----------------------|
| 8.5.0   | The class was added. |
