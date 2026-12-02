<?php

namespace UPJV;

class MesDates
{
    public function demain(): string
    {
        $tomorrow = new \DateTimeImmutable('tomorrow');

        return (string) json_encode([
            'demain' => $tomorrow->format('d-m-Y'),
        ]);
    }
}