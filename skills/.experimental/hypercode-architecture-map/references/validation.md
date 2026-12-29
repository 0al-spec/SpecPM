# Check the example

Save the two fenced examples in SKILL.md as map.hc and map.hcs in an empty directory.
With Hypercode on PATH, run each command from that directory.

```sh
hypercode parse map.hc
hypercode validate map.hc --hcs map.hcs
hypercode validate map.hc --hcs map.hcs --ctx mode=embedded
```

Check the default and embedded presentation boundaries against the source.
Record the exact CLI version or binary digest. If unavailable, report the
unchecked profiles and retain the map as a draft.
