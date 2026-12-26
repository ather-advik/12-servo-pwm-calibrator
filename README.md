# servo-pwm-calibrator

A linear map from a measured angle range to a pulse-width range. It makes endpoint assumptions visible instead of hiding them in a hardware-specific constant.

## How it works

Given increasing angle and pulse endpoints, the function linearly interpolates pulse width and rejects commands outside the calibrated angle range.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
py -m servo_pwm_calibrator '{"angle_deg":90,"angle_min_deg":0,"angle_max_deg":180,"pulse_min_us":500,"pulse_max_us":2500}'
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

The result is microseconds, but the code does not calibrate a real servo or drive a PWM pin. Actual endpoints vary across servos and should be measured safely before hardware use.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
