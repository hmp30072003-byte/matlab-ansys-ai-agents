# Fixed-Point Word-Length & Overflow Quantization Auditor — API & Parameter Reference

## Target Engineering APIs
- `Fixed-Point Designer`
- `fi`
- `fxpOptimizationOptions`

## Standard Parameter Bounds
| Parameter | Type | Safe Range | Units |
| --- | --- | --- | --- |
| `dry_run` | `bool` | `true` / `false` | flag |
| `output` | `path` | writable directory | path |
| `ambient_temp_c` | `float` | `-40.0 .. 85.0` | degC |
| `safety_factor_target` | `float` | `>= 1.0` | ratio |

## Error Handling & Troubleshooting
- **Missing proprietary runtime**: Falls back to deterministic Python mock kernel
  when `--dry-run` is set or when the vendor package is not installed.
- **Validation `ValueError`**: Check input JSON types and physical bounds (non-zero
  denominators, positive load/frequency values).
- **Permission errors on `--output`**: Pass a clean subdirectory such as `./out`.
