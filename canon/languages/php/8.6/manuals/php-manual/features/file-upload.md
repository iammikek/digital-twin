<!-- Source: PHP Documentation, php/doc-en, features/file-upload.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

# Handling file uploads

## POST method uploads

This feature lets people upload both text and binary files. With PHP's authentication and file manipulation functions, you have full control over who is allowed to upload and what is to be done with the file once it has been uploaded.

PHP is capable of receiving file uploads from any RFC-1867 compliant browser.

> [!NOTE]
> See also the [file_uploads](#ini.file-uploads), [upload_max_filesize](#ini.upload-max-filesize), [upload_tmp_dir](#ini.upload-tmp-dir), [post_max_size](#ini.post-max-size) and [max_input_time](#ini.max-input-time) directives in `php.ini`

PHP also supports PUT-method file uploads as used by Netscape Composer and W3C's Amaya clients. See the [PUT Method Support](#features.file-upload.put-method) for more details.

<div class="example">

<div class="title">

File Upload Form

</div>

A file upload screen can be built by creating a special form which looks something like this:

```
<!-- The data encoding type, enctype, MUST be specified as below -->
<form enctype="multipart/form-data" action="__URL__" method="POST">
    <!-- MAX_FILE_SIZE must precede the file input field -->
    <input type="hidden" name="MAX_FILE_SIZE" value="30000" />
    <!-- Name of input element determines name in $_FILES array -->
    Send this file: <input name="userfile" type="file" />
    <input type="submit" value="Send File" />
</form>

     
```

The `__URL__` in the above example should be replaced, and point to a PHP file.

The `MAX_FILE_SIZE` hidden field (measured in bytes) must precede the file input field, and its value is the maximum filesize accepted by PHP. This form element should always be used as it saves users the trouble of waiting for a big file being transferred only to find that it was too large and the transfer failed. Keep in mind: fooling this setting on the browser side is quite easy, so never rely on files with a greater size being blocked by this feature. It is merely a convenience feature for users on the client side of the application. The PHP settings (on the server side) for maximum-size, however, cannot be fooled.

</div>

> [!NOTE]
> Be sure your file upload form has attribute `enctype="multipart/form-data"` otherwise the file upload will not work.

The global `$_FILES` will contain all the uploaded file information. Its contents from the example form are as follows. Note that this assumes the use of the file upload name *userfile*, as used in the example script above. This can be any name.

`$_FILES['userfile']['name']`  
The original name of the file on the client machine.

`$_FILES['userfile']['type']`  
The mime type of the file, if the browser provided this information. An example would be `"image/gif"`. This mime type is however not checked on the PHP side and therefore do not take its value for granted.

`$_FILES['userfile']['size']`  
The size, in bytes, of the uploaded file.

`$_FILES['userfile']['tmp_name']`  
The temporary filename of the file in which the uploaded file was stored on the server.

`$_FILES['userfile']['error']`  
The [error code](#features.file-upload.errors) associated with this file upload.

`$_FILES['userfile']['full_path']`  
The full path as submitted by the browser. This value does not always contain a real directory structure, and cannot be trusted. Available as of PHP 8.1.0.

Files will, by default be stored in the server's default temporary directory, unless another location has been given with the [upload_tmp_dir](#ini.upload-tmp-dir) directive in `php.ini`. The server's default directory can be changed by setting the environment variable `TMPDIR` in the environment in which PHP runs. Setting it using `putenv` from within a PHP script will not work. This environment variable can also be used to make sure that other operations are working on uploaded files, as well.

<div class="example">

<div class="title">

Validating file uploads

</div>

See also the function entries for `is_uploaded_file` and `move_uploaded_file` for further information. The following example will process the file upload that came from a form.

```
<?php
$uploaddir = '/var/www/uploads/';
$uploadfile = $uploaddir . basename($_FILES['userfile']['name']);

echo '<pre>';
if (move_uploaded_file($_FILES['userfile']['tmp_name'], $uploadfile)) {
    echo "File is valid, and was successfully uploaded.\n";
} else {
    echo "Possible file upload attack!\n";
}

echo 'Here is some more debugging info:';
print_r($_FILES);

print "</pre>";

?>

     
```

</div>

The PHP script which receives the uploaded file should implement whatever logic is necessary for determining what should be done with the uploaded file. You can, for example, use the `$_FILES['userfile']['size']` variable to throw away any files that are either too small or too big. You could use the `$_FILES['userfile']['type']` variable to throw away any files that didn't match a certain type criteria, but use this only as first of a series of checks, because this value is completely under the control of the client and not checked on the PHP side. Also, you could use `$_FILES['userfile']['error']` and plan your logic according to the [error codes](#features.file-upload.errors). Whatever the logic, you should either delete the file from the temporary directory or move it elsewhere.

If no file is selected for upload in your form, PHP will return `$_FILES['userfile']['size']` as 0, and `$_FILES['userfile']['tmp_name']` as none.

The file will be deleted from the temporary directory at the end of the request if it has not been moved away or renamed.

<div class="example">

<div class="title">

Uploading array of files

</div>

PHP supports [HTML array feature](#faq.html.arrays) even with files.

```
<form action="" method="post" enctype="multipart/form-data">
<p>Pictures:
<input type="file" name="pictures[]" />
<input type="file" name="pictures[]" />
<input type="file" name="pictures[]" />
<input type="submit" value="Send" />
</p>
</form>

     
```

```
<?php
foreach ($_FILES["pictures"]["error"] as $key => $error) {
    if ($error == UPLOAD_ERR_OK) {
        $tmp_name = $_FILES["pictures"]["tmp_name"][$key];
        // basename() may prevent filesystem traversal attacks;
        // further validation/sanitization of the filename may be appropriate
        $name = basename($_FILES["pictures"]["name"][$key]);
        move_uploaded_file($tmp_name, "data/$name");
    }
}
?>

     
```

</div>

File upload progress bar can be implemented using [Session Upload Progress](#session.upload-progress).

## Error Messages Explained

PHP returns an appropriate error code along with the file array. The error code can be found in the `error` segment of the file array that is created during the file upload by PHP. In other words, the error might be found in `$_FILES['userfile']['error']`.

The value of this error code is one of the `UPLOAD_ERR_*` constants.

## Common Pitfalls

The `MAX_FILE_SIZE` item cannot specify a file size greater than the file size that has been set in the [upload_max_filesize](#ini.upload-max-filesize) in the `php.ini` file. The default is 2 megabytes.

If a memory limit is enabled, a larger [memory_limit](#ini.memory-limit) may be needed. Make sure you set [memory_limit](#ini.memory-limit) large enough.

If [max_execution_time](#ini.max-execution-time) is set too small, script execution may exceed the configured value. Make sure you set `max_execution_time` large enough.

> [!NOTE]
> [max_execution_time](#ini.max-execution-time) only affects the execution time of the script itself. Any time spent on activity that happens outside the execution of the script such as system calls using `system`, the `sleep` function, database queries, time taken by the file upload process, etc. is not included when determining the maximum time that the script has been running.

> [!WARNING]
> [max_input_time](#ini.max-input-time) sets the maximum time, in seconds, the script is allowed to receive input; this includes file uploads. For large or multiple files, or users on slower connections, the default of `60` seconds may be exceeded.

If [post_max_size](#ini.post-max-size) is set too small, large files cannot be uploaded. Make sure you set `post_max_size` large enough.

The [max_file_uploads](#ini.max-file-uploads) configuration setting controls the maximum number of files that can be uploaded in one request. If more files are uploaded than the limit, then `$_FILES` will stop processing files once the limit is reached. For example, if [max_file_uploads](#ini.max-file-uploads) is set to `10`, then `$_FILES` will never contain more than 10 items.

Not validating which file you operate on may mean that users can access sensitive information in other directories.

Due to the large number of directory listing styles we cannot guarantee that files with exotic names (like containing spaces) are handled properly.

A developer may not mix normal `input` fields and file upload fields in the same form variable (by using an `input` name like `foo[]`).

## Uploading multiple files

Multiple files can be uploaded using different `name` for `input`.

It is also possible to upload multiple files simultaneously and have the information organized automatically in arrays for you. To do so, you need to use the same array submission syntax in the HTML form as you do with multiple selects and checkboxes:

<div class="example">

<div class="title">

Uploading multiple files

</div>

```
<form action="file-upload.php" method="post" enctype="multipart/form-data">
  Send these files:<br />
  <input name="userfile[]" type="file" /><br />
  <input name="userfile[]" type="file" /><br />
  <input type="submit" value="Send files" />
</form>

     
```

</div>

When the above form is submitted, the arrays `$_FILES['userfile']`, `$_FILES['userfile']['name']`, and `$_FILES['userfile']['size']` will be initialized.

For instance, assume that the filenames `/home/test/review.html` and `/home/test/xwp.out` are submitted. In this case, `$_FILES['userfile']['name'][0]` would contain the value `review.html`, and `$_FILES['userfile']['name'][1]` would contain the value `xwp.out`. Similarly, `$_FILES['userfile']['size'][0]` would contain `review.html`'s file size, and so forth.

`$_FILES['userfile']['name'][0]`, `$_FILES['userfile']['tmp_name'][0]`, `$_FILES['userfile']['size'][0]`, and `$_FILES['userfile']['type'][0]` are also set.

> [!WARNING]
> The [max_file_uploads](#ini.max-file-uploads) configuration setting acts as a limit on the number of files that can be uploaded in one request. You will need to ensure that your form does not try to upload more files in one request than this limit.

<div class="example">

<div class="title">

Uploading an entire directory

</div>

In HTML file upload fields, it is possible to upload an entire directory with the `webkitdirectory` attribute. This feature is supported in most modern browsers.

With the `full_path` information, it is possible to store the relative paths, or reconstruct the same directory in the server.

```
<form action="file-upload.php" method="post" enctype="multipart/form-data">
  Send this directory:<br />
  <input name="userfile[]" type="file" webkitdirectory multiple />
  <input type="submit" value="Send files" />
</form>

     
```

</div>

> [!WARNING]
> The `webkitdirectory` attribute is non-standard and is not on a standards track. Do not use it on production sites facing the Web: it will not work for every user. There may also be large incompatibilities between implementations and the behavior may change in the future.
>
> PHP only parses the relative path information submitted by the browser/user-agent, and passes that information to the `$_FILES` array. There is no guarantee that the values in the `full_path` array contains a real directory structure, and the PHP application must not trust this information.

## PUT method support

PHP provides support for the HTTP PUT method used by some clients to store files on a server. PUT requests are much simpler than a file upload using POST requests and they look something like this:

<div class="informalexample">

```
PUT /path/filename.html HTTP/1.1

     
```

</div>

This would normally mean that the remote client would like to save the content that follows as: `/path/filename.html` in your web tree. It is obviously not a good idea for Apache or PHP to automatically let everybody overwrite any files in your web tree. So, to handle such a request you have to first tell your web server that you want a certain PHP script to handle the request. In Apache you do this with the *Script* directive. It can be placed almost anywhere in your Apache configuration file. A common place is inside a `<Directory>` block or perhaps inside a `<VirtualHost>` block. A line like this would do the trick:

<div class="informalexample">

    Script PUT /put.php

         

</div>

This tells Apache to send all PUT requests for URIs that match the context in which you put this line to the `put.php` script. This assumes, of course, that you have PHP enabled for the `.php` extension and PHP is active. The destination resource for all PUT requests to this script has to be the script itself, not a filename the uploaded file should have.

With PHP you would then do something like the following in your put.php. This would copy the contents of the uploaded file to the file `myputfile.ext` on the server. You would probably want to perform some checks and/or authenticate the user before performing this file copy.

<div class="example">

<div class="title">

Saving HTTP PUT files

</div>

```
<?php
/* PUT data comes in on the stdin stream */
$putdata = fopen("php://input", "r");

/* Open a file for writing */
$fp = fopen("myputfile.ext", "w");

/* Read the data 1 KB at a time
   and write to the file */
while ($data = fread($putdata, 1024))
  fwrite($fp, $data);

/* Close the streams */
fclose($fp);
fclose($putdata);
?>

     
```

</div>

## See Also

[Filesystem Security](#security.filesystem)
