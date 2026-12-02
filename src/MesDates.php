<?php

/**
 * Date helpers for the TP6 project.
 *
 * PHP version 8
 *
 * @category UPJV
 * @package  UPJV
 * @author   Sherlock3645 <356148957+Sherlock3645@users.noreply.github.com>
 * @license  https://opensource.org/licenses/MIT MIT
 * @link     https://github.com/Sherlock3645/tp6
 */

namespace UPJV;

/**
 * Provides date-related methods.
 *
 * @category UPJV
 * @package  UPJV
 * @author   Sherlock3645 <356148957+Sherlock3645@users.noreply.github.com>
 * @license  https://opensource.org/licenses/MIT MIT
 * @link     https://github.com/Sherlock3645/tp6
 */
class MesDates
{
    /**
     * Returns tomorrow's date as a JSON string.
     *
     * @return string JSON containing tomorrow's date.
     */
    public function demain(): string
    {
        $tomorrow = new \DateTimeImmutable('tomorrow');

        return (string) json_encode([
            'demain' => $tomorrow->format('d-m-Y'),
        ]);
    }
}
