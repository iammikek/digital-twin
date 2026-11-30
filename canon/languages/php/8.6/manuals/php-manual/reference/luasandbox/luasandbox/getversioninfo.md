<!-- Source: PHP Documentation, php/doc-en, reference/luasandbox/luasandbox/getversioninfo.xml. Licensed CC BY 3.0. Copied for personal reference; not an official PHP release document. -->

LuaSandbox::getVersionInfo

Return the versions of LuaSandbox and Lua

# Description

    array LuaSandbox::getVersionInfo()

Returns the versions of LuaSandbox and Lua.

# Parameters

# Return Values

Returns an array with two keys:

| element | type | description |
|----|----|----|
| LuaSandbox | `string` | The version of the LuaSandbox extension. |
| Lua | `string` | The library name and version as defined by the LUA_RELEASE macro, for example, "Lua 5.1.5". |
