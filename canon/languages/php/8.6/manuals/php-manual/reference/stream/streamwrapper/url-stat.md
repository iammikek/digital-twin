<!-- Source: PHP Documentation, php/doc-en, reference/stream/streamwrapper/url-stat.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

streamWrapper::url_stat

Retrieve information about a file

# Description

    array streamWrapper::url_stat(string $path, int $flags)

This method is called in response to all `stat` related functions, such as: `copy`, `fileperms`, `fileinode`, `filesize`, `fileowner`, `filegroup`, `fileatime`, `filemtime`, `filectime`, `filetype`, `is_writable`, `is_readable`, `is_executable`, `is_file`, `is_dir`, `is_link`, `file_exists`, `lstat`, `stat`, SplFileInfo::getPerms, SplFileInfo::getInode, SplFileInfo::getSize, SplFileInfo::getOwner, SplFileInfo::getGroup, SplFileInfo::getATime, SplFileInfo::getMTime, SplFileInfo::getCTime, SplFileInfo::getType, SplFileInfo::isWritable, SplFileInfo::isReadable, SplFileInfo::isExecutable, SplFileInfo::isFile, SplFileInfo::isDir, SplFileInfo::isLink, RecursiveDirectoryIterator::hasChildren

# Parameters

`path`  
The file path or URL to stat. Note that in the case of a URL, it must be a :// delimited URL. Other URL forms are not supported.

`flags`  
Holds additional flags set by the streams API. It can hold one or more of the following values OR'd together.

| Flag | Description |
|----|----|
| STREAM_URL_STAT_LINK | For resources with the ability to link to other resource (such as an HTTP Location: forward, or a filesystem symlink). This flag specified that only information about the link itself should be returned, not the resource pointed to by the link. This flag is set in response to calls to `lstat`, `is_link`, or `filetype`. |
| STREAM_URL_STAT_QUIET | If this flag is set, your wrapper should not raise any errors. If this flag is not set, you are responsible for reporting errors using the `trigger_error` function during stating of the path. |

# Return Values

Should return an `array` with the same elements as `stat` does. Unknown or unavailable values should be set to a rational value (usually `0`). Special attention should be paid to `mode` as documented under `stat`. Should return `false` on failure.

# Errors/Exceptions

# Notes

# See Also

`stat`, streamwrapper::stream_stat
